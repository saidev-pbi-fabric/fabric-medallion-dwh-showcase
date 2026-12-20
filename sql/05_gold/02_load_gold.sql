/*
Rebuilds the gold dimensions and sales fact in one transaction.
Deploy the gold tables first. Call gold.load_gold outside a transaction with the
pipeline run ID after silver.check_silver passes for the current silver load.
Run one pipeline execution at a time. Retry an interrupted run with the same run ID.
Each load publishes the four tables and appends attempt events to audit.gold_load_log.
The procedure success event stores the verified silver attempt ID in load_attempt_id.
A load error rolls back the tables before the failure is logged.
ROW_NUMBER assigns customer and product keys again on every load. Keys can change
between loads, which is safe only while the fact and dimensions reload together.
Historical sales use current product details.
*/

CREATE OR ALTER PROCEDURE gold.load_gold
    @run_id varchar(64)
AS
BEGIN
    SET NOCOUNT ON;

    IF NULLIF(TRIM(@run_id), '') IS NULL
        THROW 50012, 'Supply the pipeline run ID to gold.load_gold.', 1;

    IF @@TRANCOUNT > 0
        THROW 50008, 'Call gold.load_gold outside a transaction.', 1;

    SET IMPLICIT_TRANSACTIONS OFF;

    DECLARE @attempt_id uniqueidentifier = NEWID();
    DECLARE @procedure_target varchar(257) = 'gold.load_gold';
    DECLARE @target_table varchar(257) = @procedure_target;
    DECLARE @run_start_utc datetime2(6) = SYSUTCDATETIME();
    DECLARE @previous_event_utc datetime2(6);
    DECLARE @load_start_utc datetime2(6), @load_end_utc datetime2(6);
    DECLARE @load_order int = 1, @rows_loaded int;
    DECLARE @unknown_key int = -1;
    DECLARE @unknown_name varchar(50) = 'Unknown', @not_available varchar(50) = 'n/a';
    DECLARE @silver_load_attempt_id uniqueidentifier, @current_silver_attempt_id uniqueidentifier;
    DECLARE @silver_status varchar(32);
    DECLARE @checked_load_attempt_id uniqueidentifier, @silver_check_status varchar(32);
    DECLARE @sales_rows bigint, @date_count int;
    DECLARE @first_date date, @last_date date;
    DECLARE @first_order date, @last_order date, @first_ship date, @last_ship date,
            @first_due date, @last_due date;
    DECLARE @error_message nvarchar(4000), @logging_error nvarchar(4000), @combined_error nvarchar(2048);

    SELECT @previous_event_utc = MAX(load_end_utc)
    FROM audit.gold_load_log
    WHERE run_id = @run_id OR (target_table = @procedure_target AND status = 'succeeded');

    IF @run_start_utc <= @previous_event_utc
        SET @run_start_utc = DATEADD(microsecond, 1, @previous_event_utc);

    SET @load_start_utc = @run_start_utc;

    -- Close abandoned attempts for this run and record the new start together.
    ;WITH open_attempts AS (
        SELECT started.run_id, started.target_table, started.attempt_id,
               started.load_attempt_id, started.load_start_utc
        FROM audit.gold_load_log AS started
        WHERE started.status = 'started'
          AND NOT EXISTS (
              SELECT 1
              FROM audit.gold_load_log AS finished
              WHERE finished.run_id = started.run_id
                AND finished.target_table = started.target_table
                AND finished.attempt_id = started.attempt_id
                AND finished.status IN ('succeeded', 'failed')
          )
    ), attempt_events AS (
        SELECT @run_id AS run_id, @procedure_target AS target_table,
               @attempt_id AS attempt_id, CAST(NULL AS uniqueidentifier) AS load_attempt_id,
               @run_start_utc AS load_start_utc,
               'started' AS status, CAST(NULL AS varchar(max)) AS error_message
        UNION ALL
        SELECT run_id, target_table, attempt_id, load_attempt_id, load_start_utc, 'failed',
               'Unfinished attempt closed by a retry of the same run ID.'
        FROM open_attempts
        WHERE run_id = @run_id
    )
    INSERT INTO audit.gold_load_log (
        run_id, target_table, attempt_id, load_attempt_id, load_start_utc, load_end_utc, status, error_message
    )
    SELECT run_id, target_table, attempt_id, load_attempt_id, load_start_utc, @run_start_utc, status, error_message
    FROM attempt_events
    WHERE NOT EXISTS (SELECT 1 FROM open_attempts WHERE run_id <> @run_id);

    IF @@ROWCOUNT = 0
        THROW 50013, 'Another gold run has an unfinished attempt.', 1;

    BEGIN TRY
        BEGIN TRANSACTION;

        -- The latest silver attempt for this run must be the current committed load.
        SELECT TOP (1) @silver_load_attempt_id = attempt_id, @silver_status = status
        FROM audit.silver_load_log
        WHERE run_id = @run_id AND target_table = 'silver.load_silver'
        ORDER BY load_start_utc DESC, load_end_utc DESC;

        SELECT TOP (1) @current_silver_attempt_id = attempt_id
        FROM audit.silver_load_log
        WHERE target_table = 'silver.load_silver' AND status = 'succeeded'
        ORDER BY load_end_utc DESC, load_start_utc DESC;

        SELECT TOP (1) @checked_load_attempt_id = load_attempt_id, @silver_check_status = status
        FROM audit.silver_load_log
        WHERE run_id = @run_id AND target_table = 'silver.check_silver'
        ORDER BY load_start_utc DESC, load_end_utc DESC;

        IF @silver_load_attempt_id IS NULL OR @silver_status <> 'succeeded'
           OR @current_silver_attempt_id IS NULL OR @current_silver_attempt_id <> @silver_load_attempt_id
           OR @checked_load_attempt_id IS NULL OR @checked_load_attempt_id <> @silver_load_attempt_id
           OR @silver_check_status <> 'succeeded'
            THROW 50014, 'Gold requires a passed silver check for this run and the current silver load.', 1;

        WHILE @load_order <= 4
        BEGIN
            SET @target_table = CASE @load_order
                WHEN 1 THEN 'gold.dim_customers'
                WHEN 2 THEN 'gold.dim_products'
                WHEN 3 THEN 'gold.dim_date'
                WHEN 4 THEN 'gold.fact_sales'
            END;
            SET @load_start_utc = SYSUTCDATETIME();
            IF @load_start_utc < @run_start_utc
                SET @load_start_utc = @run_start_utc;

            IF @load_order = 1
            BEGIN
                TRUNCATE TABLE gold.dim_customers;

                INSERT INTO gold.dim_customers (
                    customer_key, customer_id, customer_number, first_name, last_name,
                    country, marital_status, gender, birthdate, create_date
                )
                SELECT ROW_NUMBER() OVER (ORDER BY crm.cst_id),
                       crm.cst_id, crm.cst_key, crm.cst_firstname, crm.cst_lastname,
                       location.cntry, crm.cst_marital_status,
                       COALESCE(NULLIF(crm.cst_gndr, @not_available), erp.gen, @not_available),
                       erp.bdate, crm.cst_create_date
                FROM silver.crm_cust_info AS crm
                LEFT JOIN silver.erp_cust_az12 AS erp ON crm.cst_key = erp.cid
                LEFT JOIN silver.erp_loc_a101 AS location ON crm.cst_key = location.cid
                UNION ALL
                SELECT @unknown_key, @unknown_key, @not_available, @unknown_name, @unknown_name,
                       @not_available, @not_available, @not_available, NULL, NULL;

                SET @rows_loaded = @@ROWCOUNT;
            END
            ELSE IF @load_order = 2
            BEGIN
                TRUNCATE TABLE gold.dim_products;

                INSERT INTO gold.dim_products (
                    product_key, product_id, product_number, product_name, category_id,
                    category, subcategory, maintenance, cost, product_line, start_date
                )
                SELECT ROW_NUMBER() OVER (ORDER BY product.prd_start_dt, product.prd_key),
                       product.prd_id, product.prd_key, product.prd_nm, COALESCE(category.id, @not_available),
                       COALESCE(category.cat, @not_available), COALESCE(category.subcat, @not_available),
                       COALESCE(category.maintenance, @not_available), product.prd_cost,
                       product.prd_line, product.prd_start_dt
                FROM silver.crm_prd_info AS product
                LEFT JOIN silver.erp_px_cat_g1v2 AS category ON product.cat_id = category.id
                WHERE product.prd_end_dt IS NULL
                UNION ALL
                SELECT @unknown_key, @unknown_key, @not_available, @unknown_name, @not_available,
                       @not_available, @not_available, @not_available, NULL, @not_available, NULL;

                SET @rows_loaded = @@ROWCOUNT;
            END
            ELSE IF @load_order = 3
            BEGIN
                SELECT @sales_rows = COUNT_BIG(*),
                       @first_order = MIN(sls_order_dt), @last_order = MAX(sls_order_dt),
                       @first_ship = MIN(sls_ship_dt), @last_ship = MAX(sls_ship_dt),
                       @first_due = MIN(sls_due_dt), @last_due = MAX(sls_due_dt)
                FROM silver.crm_sales_details;

                SELECT @first_date = MIN(first_date), @last_date = MAX(last_date)
                FROM (
                    SELECT @first_order AS first_date, @last_order AS last_date
                    UNION ALL SELECT @first_ship, @last_ship
                    UNION ALL SELECT @first_due, @last_due
                ) AS date_bounds;

                SET @date_count = COALESCE(DATEDIFF(day, @first_date, @last_date) + 1, 0);
                IF @date_count > @sales_rows
                    THROW 50015, 'The gold date range needs more days than there are rows in silver.crm_sales_details.', 1;

                TRUNCATE TABLE gold.dim_date;

                -- Sales rows supply an unbroken sequence. Their values only order the sequence.
                ;WITH date_source AS (
                    SELECT TOP (@date_count) sls_ord_num, sls_prd_key
                    FROM silver.crm_sales_details
                    ORDER BY sls_ord_num, sls_prd_key
                ), calendar AS (
                    SELECT DATEADD(day, CAST(ROW_NUMBER() OVER (ORDER BY sls_ord_num, sls_prd_key) - 1 AS int),
                                   @first_date) AS full_date
                    FROM date_source
                )
                INSERT INTO gold.dim_date (
                    date_key, full_date, [year], [quarter], month_number, month_name, week_day_number, week_day_name
                )
                SELECT CONVERT(int, CONVERT(char(8), full_date, 112)), full_date,
                       YEAR(full_date), DATEPART(quarter, full_date), MONTH(full_date), DATENAME(month, full_date),
                       ((DATEDIFF(day, CAST('19000101' AS date), full_date) % 7 + 7) % 7) + 1,
                       DATENAME(weekday, full_date)
                FROM calendar;

                SET @rows_loaded = @@ROWCOUNT;
            END
            ELSE
            BEGIN
                TRUNCATE TABLE gold.fact_sales;

                INSERT INTO gold.fact_sales (
                    order_number, product_key, customer_key, order_date, shipping_date,
                    due_date, sales_amount, quantity, price
                )
                SELECT sale.sls_ord_num, COALESCE(product.product_key, @unknown_key),
                       COALESCE(customer.customer_key, @unknown_key), sale.sls_order_dt, sale.sls_ship_dt,
                       sale.sls_due_dt, sale.sls_sales, sale.sls_quantity, sale.sls_price
                FROM silver.crm_sales_details AS sale
                LEFT JOIN gold.dim_products AS product
                    ON sale.sls_prd_key = product.product_number AND product.product_key <> @unknown_key
                LEFT JOIN gold.dim_customers AS customer
                    ON sale.sls_cust_id = customer.customer_id AND customer.customer_key <> @unknown_key;

                SET @rows_loaded = @@ROWCOUNT;
            END;

            SET @load_end_utc = SYSUTCDATETIME();
            IF @load_end_utc < @load_start_utc
                SET @load_end_utc = @load_start_utc;

            INSERT INTO audit.gold_load_log (
                run_id, target_table, attempt_id, load_start_utc, load_end_utc, rows_loaded, status
            )
            VALUES (@run_id, @target_table, @attempt_id, @load_start_utc, @load_end_utc, @rows_loaded, 'succeeded');

            SET @load_order += 1;
        END;

        SET @target_table = @procedure_target;
        SET @load_start_utc = @run_start_utc;
        SET @load_end_utc = SYSUTCDATETIME();
        IF @load_end_utc <= @run_start_utc
            SET @load_end_utc = DATEADD(microsecond, 1, @run_start_utc);

        INSERT INTO audit.gold_load_log (
            run_id, target_table, attempt_id, load_attempt_id, load_start_utc, load_end_utc, status
        )
        VALUES (@run_id, @procedure_target, @attempt_id, @silver_load_attempt_id,
                @run_start_utc, @load_end_utc, 'succeeded');

        COMMIT TRANSACTION;
    END TRY
    BEGIN CATCH
        SET @error_message = ERROR_MESSAGE();
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;

        SET @load_end_utc = SYSUTCDATETIME();
        IF @load_end_utc <= @load_start_utc
            SET @load_end_utc = DATEADD(microsecond, 1, @load_start_utc);

        BEGIN TRY
            INSERT INTO audit.gold_load_log (
                run_id, target_table, attempt_id, load_start_utc, load_end_utc, status, error_message
            )
            SELECT @run_id, @procedure_target, @attempt_id, @run_start_utc, @load_end_utc, 'failed', @error_message
            UNION ALL
            SELECT @run_id, @target_table, @attempt_id, @load_start_utc, @load_end_utc, 'failed', @error_message
            WHERE @target_table <> @procedure_target;
        END TRY
        BEGIN CATCH
            SET @logging_error = ERROR_MESSAGE();
            SET @combined_error = N'Gold load failed. ' + REPLACE(LEFT(@error_message, 490), N'%', N'%%')
                + N' Failure logging also failed. ' + REPLACE(LEFT(@logging_error, 490), N'%', N'%%');
            THROW 50016, @combined_error, 1;
        END CATCH;

        THROW;
    END CATCH;
END;
