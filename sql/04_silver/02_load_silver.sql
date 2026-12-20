/*
Reloads six silver data tables in course order. The loader refreshes silver.sales_stage
once, then uses it to load accepted sales and save rejected source rows by run ID.
The work table retains the latest committed classification for inspection.
Deploy script 01 first. After bronze succeeds, call silver.load_silver outside a
transaction with the pipeline run ID.
The pipeline enforces one run at a time across bronze, silver load, and silver checks.
The started marker is a best-effort guard. With Warehouse snapshot isolation, a conflicting
concurrent write to the same table fails. An unfinished attempt for another run ID blocks
the call. After confirming an interrupted run ended, retry its run ID to close its marker.
The reloads, work table, rejects, and success events commit together. The latest
committed procedure success identifies the current snapshot. On error the loader
rolls back, records the procedure and failing target, and rethrows.
*/

CREATE OR ALTER PROCEDURE silver.load_silver
    @run_id varchar(64)
AS
BEGIN
    SET NOCOUNT ON;

    IF NULLIF(TRIM(@run_id), '') IS NULL
        THROW 50004, 'Supply the pipeline run ID to silver.load_silver.', 1;

    IF @@TRANCOUNT > 0
        THROW 50008, 'Call silver.load_silver outside a transaction.', 1;

    SET IMPLICIT_TRANSACTIONS OFF;

    DECLARE @attempt_id uniqueidentifier = NEWID();
    DECLARE @procedure_target varchar(257) = 'silver.load_silver';
    DECLARE @run_start_utc datetime2(6) = SYSUTCDATETIME();
    DECLARE @load_date date;
    DECLARE @previous_event_utc datetime2(6);
    DECLARE @load_order int = 1;
    DECLARE @target_table varchar(257) = @procedure_target;
    DECLARE @load_start_utc datetime2(6), @load_end_utc datetime2(6);
    DECLARE @rows_loaded int, @rejected_rows int;
    DECLARE @error_message nvarchar(4000), @logging_error nvarchar(4000), @combined_error nvarchar(2048);
    DECLARE @full_error nvarchar(max);

    -- Order retries and published snapshots, even when consecutive timestamps tie.
    SELECT @previous_event_utc = MAX(load_end_utc)
    FROM audit.silver_load_log
    WHERE run_id = @run_id OR (target_table = @procedure_target AND status = 'succeeded');

    IF @run_start_utc <= @previous_event_utc
        SET @run_start_utc = DATEADD(microsecond, 1, @previous_event_utc);

    SET @load_date = CAST(@run_start_utc AS date);
    SET @load_start_utc = @run_start_utc;

    -- Close abandoned attempts for this run and publish the new start in one statement.
    ;WITH open_attempts AS (
        SELECT started.run_id, started.target_table, started.attempt_id,
               started.load_attempt_id, started.load_start_utc
        FROM audit.silver_load_log AS started
        WHERE started.status = 'started'
          AND NOT EXISTS (
              SELECT 1
              FROM audit.silver_load_log AS finished
              WHERE finished.run_id = started.run_id
                AND finished.target_table = started.target_table
                AND finished.status IN ('succeeded', 'failed')
                AND finished.load_end_utc > started.load_end_utc
                AND (finished.attempt_id = started.attempt_id
                     OR (finished.attempt_id IS NULL AND started.attempt_id IS NULL
                         AND finished.load_start_utc = started.load_start_utc))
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
    INSERT INTO audit.silver_load_log (
        run_id, target_table, attempt_id, load_attempt_id, load_start_utc, load_end_utc, status, error_message
    )
    SELECT run_id, target_table, attempt_id, load_attempt_id, load_start_utc, @run_start_utc, status, error_message
    FROM attempt_events
    WHERE NOT EXISTS (SELECT 1 FROM open_attempts WHERE run_id <> @run_id);

    IF NOT EXISTS (
        SELECT 1 FROM audit.silver_load_log
        WHERE run_id = @run_id AND target_table = @procedure_target AND attempt_id = @attempt_id
    )
        THROW 50009, 'Another silver run has an unfinished attempt.', 1;

    BEGIN TRY
        BEGIN TRANSACTION;

        WHILE @load_order <= 6
        BEGIN
            SET @target_table = CASE @load_order
                WHEN 1 THEN 'silver.crm_cust_info'
                WHEN 2 THEN 'silver.crm_prd_info'
                WHEN 3 THEN 'silver.crm_sales_details'
                WHEN 4 THEN 'silver.erp_cust_az12'
                WHEN 5 THEN 'silver.erp_loc_a101'
                WHEN 6 THEN 'silver.erp_px_cat_g1v2'
            END;
            SET @load_start_utc = SYSUTCDATETIME();
            IF @load_start_utc < @run_start_utc
                SET @load_start_utc = @run_start_utc;

            IF @load_order = 1
            BEGIN
                TRUNCATE TABLE silver.crm_cust_info;

                ;WITH ranked_customer AS (
                    SELECT cst_id, cst_key, cst_firstname, cst_lastname,
                           cst_marital_status, cst_gndr, cst_create_date,
                           -- Bronze has no row ID. Sort by the source values, including padding.
                           ROW_NUMBER() OVER (
                               PARTITION BY cst_id
                               ORDER BY cst_create_date DESC,
                                        cst_key COLLATE Latin1_General_100_BIN2_UTF8, DATALENGTH(cst_key),
                                        cst_firstname COLLATE Latin1_General_100_BIN2_UTF8, DATALENGTH(cst_firstname),
                                        cst_lastname COLLATE Latin1_General_100_BIN2_UTF8, DATALENGTH(cst_lastname),
                                        cst_marital_status COLLATE Latin1_General_100_BIN2_UTF8, DATALENGTH(cst_marital_status),
                                        cst_gndr COLLATE Latin1_General_100_BIN2_UTF8, DATALENGTH(cst_gndr)
                           ) AS recency
                    FROM bronze.crm_cust_info
                    WHERE cst_id IS NOT NULL
                )
                INSERT INTO silver.crm_cust_info (
                    cst_id, cst_key, cst_firstname, cst_lastname, cst_marital_status,
                    cst_gndr, cst_create_date, dwh_create_date
                )
                SELECT cst_id, cst_key, TRIM(cst_firstname), TRIM(cst_lastname),
                       CASE UPPER(TRIM(cst_marital_status))
                           WHEN 'S' THEN 'Single' WHEN 'M' THEN 'Married' ELSE 'n/a'
                       END,
                       CASE UPPER(TRIM(cst_gndr))
                           WHEN 'F' THEN 'Female' WHEN 'M' THEN 'Male' ELSE 'n/a'
                       END,
                       cst_create_date, @load_start_utc
                FROM ranked_customer
                WHERE recency = 1;

                SELECT @rows_loaded = COUNT(*) FROM silver.crm_cust_info;
            END
            ELSE IF @load_order = 2
            BEGIN
                TRUNCATE TABLE silver.crm_prd_info;

                -- Use the source key for history and keep extracted IDs without a category match.
                INSERT INTO silver.crm_prd_info (
                    prd_id, cat_id, prd_key, prd_nm, prd_cost, prd_line,
                    prd_start_dt, prd_end_dt, dwh_create_date
                )
                SELECT prd_id, REPLACE(LEFT(prd_key, 5), '-', '_'),
                       SUBSTRING(prd_key, 7, LEN(prd_key)), prd_nm, ISNULL(prd_cost, 0),
                       CASE UPPER(TRIM(prd_line))
                           WHEN 'M' THEN 'Mountain' WHEN 'R' THEN 'Road'
                           WHEN 'S' THEN 'Other Sales' WHEN 'T' THEN 'Touring'
                           ELSE 'n/a'
                       END,
                       CAST(prd_start_dt AS date),
                       DATEADD(day, -1, CAST(LEAD(prd_start_dt) OVER (
                           PARTITION BY prd_key ORDER BY prd_start_dt, prd_id
                       ) AS date)),
                       @load_start_utc
                FROM bronze.crm_prd_info;

                SELECT @rows_loaded = COUNT(*) FROM silver.crm_prd_info;
            END
            ELSE IF @load_order = 3
            BEGIN
                TRUNCATE TABLE silver.crm_sales_details;

                SET @target_table = 'silver.sales_stage';
                TRUNCATE TABLE silver.sales_stage;

                -- Both repairs use the original bronze amounts. Classify each row once.
                ;WITH sales_repaired AS (
                    SELECT
                        source.*,
                        CASE
                            WHEN source.sls_sales IS NULL OR source.sls_sales <= 0
                              OR source.sls_sales <> source.sls_quantity * ABS(CAST(source.sls_price AS bigint))
                            THEN source.sls_quantity * ABS(CAST(source.sls_price AS bigint))
                            ELSE source.sls_sales
                        END AS repaired_sales,
                        CASE
                            WHEN source.sls_price IS NULL OR source.sls_price <= 0
                            THEN CAST(source.sls_sales AS bigint) / NULLIF(source.sls_quantity, 0)
                            ELSE source.sls_price
                        END AS repaired_price
                    FROM bronze.crm_sales_details AS source
                ), sales_classified AS (
                    SELECT *,
                        CASE
                            WHEN sls_quantity IS NULL OR sls_quantity <= 0
                                THEN 'Quantity is missing or nonpositive'
                            WHEN repaired_sales IS NULL OR repaired_sales NOT BETWEEN 1 AND 2147483647
                                THEN 'Repaired sales is missing, nonpositive, or outside int range'
                            WHEN repaired_price IS NULL OR repaired_price NOT BETWEEN 1 AND 2147483647
                                THEN 'Repaired price is missing, nonpositive, or outside int range'
                            WHEN repaired_sales <> sls_quantity * repaired_price
                                THEN 'Repaired sales does not equal quantity times repaired price'
                        END AS reject_reason
                    FROM sales_repaired
                )
                INSERT INTO silver.sales_stage (
                    sls_ord_num, sls_prd_key, sls_cust_id, sls_order_dt, sls_ship_dt, sls_due_dt,
                    sls_sales, sls_quantity, sls_price, repaired_sales, repaired_price, reject_reason
                )
                SELECT sls_ord_num, sls_prd_key, sls_cust_id, sls_order_dt, sls_ship_dt, sls_due_dt,
                       sls_sales, sls_quantity, sls_price, repaired_sales, repaired_price, reject_reason
                FROM sales_classified;

                SET @target_table = 'silver.sales_rejects';
                DELETE FROM silver.sales_rejects WHERE run_id = @run_id;

                INSERT INTO silver.sales_rejects (
                    run_id, sls_ord_num, sls_prd_key, sls_cust_id, sls_order_dt, sls_ship_dt,
                    sls_due_dt, sls_sales, sls_quantity, sls_price, reject_reason, dwh_create_date
                )
                SELECT @run_id, sls_ord_num, sls_prd_key, sls_cust_id, sls_order_dt, sls_ship_dt,
                       sls_due_dt, sls_sales, sls_quantity, sls_price, reject_reason, @load_start_utc
                FROM silver.sales_stage
                WHERE reject_reason IS NOT NULL;

                SELECT @rejected_rows = COUNT(*) FROM silver.sales_rejects WHERE run_id = @run_id;

                SET @target_table = 'silver.crm_sales_details';
                INSERT INTO silver.crm_sales_details (
                    sls_ord_num, sls_prd_key, sls_cust_id, sls_order_dt, sls_ship_dt,
                    sls_due_dt, sls_sales, sls_quantity, sls_price, dwh_create_date
                )
                SELECT sls_ord_num, sls_prd_key, sls_cust_id,
                       CASE WHEN sls_order_dt BETWEEN 10000000 AND 99999999
                            THEN TRY_CONVERT(date, CONVERT(varchar(11), sls_order_dt), 112) END,
                       CASE WHEN sls_ship_dt BETWEEN 10000000 AND 99999999
                            THEN TRY_CONVERT(date, CONVERT(varchar(11), sls_ship_dt), 112) END,
                       CASE WHEN sls_due_dt BETWEEN 10000000 AND 99999999
                            THEN TRY_CONVERT(date, CONVERT(varchar(11), sls_due_dt), 112) END,
                       TRY_CONVERT(int, repaired_sales), sls_quantity,
                       TRY_CONVERT(int, repaired_price), @load_start_utc
                FROM silver.sales_stage
                WHERE reject_reason IS NULL;

                SELECT @rows_loaded = COUNT(*) FROM silver.crm_sales_details;
            END
            ELSE IF @load_order = 4
            BEGIN
                TRUNCATE TABLE silver.erp_cust_az12;

                INSERT INTO silver.erp_cust_az12 (cid, bdate, gen, dwh_create_date)
                SELECT CASE WHEN cid LIKE 'NAS%' THEN SUBSTRING(cid, 4, LEN(cid)) ELSE cid END,
                       CASE WHEN bdate > @load_date THEN NULL ELSE bdate END,
                       CASE
                           WHEN UPPER(TRIM(gen)) IN ('F', 'FEMALE') THEN 'Female'
                           WHEN UPPER(TRIM(gen)) IN ('M', 'MALE') THEN 'Male'
                           ELSE 'n/a'
                       END,
                       @load_start_utc
                FROM bronze.erp_cust_az12;

                SELECT @rows_loaded = COUNT(*) FROM silver.erp_cust_az12;
            END
            ELSE IF @load_order = 5
            BEGIN
                TRUNCATE TABLE silver.erp_loc_a101;

                INSERT INTO silver.erp_loc_a101 (cid, cntry, dwh_create_date)
                SELECT REPLACE(cid, '-', ''),
                       CASE
                           WHEN TRIM(cntry) = 'DE' THEN 'Germany'
                           WHEN TRIM(cntry) IN ('US', 'USA') THEN 'United States'
                           WHEN NULLIF(TRIM(cntry), '') IS NULL THEN 'n/a'
                           ELSE TRIM(cntry)
                       END,
                       @load_start_utc
                FROM bronze.erp_loc_a101;

                SELECT @rows_loaded = COUNT(*) FROM silver.erp_loc_a101;
            END
            ELSE IF @load_order = 6
            BEGIN
                TRUNCATE TABLE silver.erp_px_cat_g1v2;

                INSERT INTO silver.erp_px_cat_g1v2 (id, cat, subcat, maintenance, dwh_create_date)
                SELECT id, cat, subcat, maintenance, @load_start_utc
                FROM bronze.erp_px_cat_g1v2;

                SELECT @rows_loaded = COUNT(*) FROM silver.erp_px_cat_g1v2;
            END;

            SET @load_end_utc = SYSUTCDATETIME();
            IF @load_end_utc < @load_start_utc
                SET @load_end_utc = @load_start_utc;

            INSERT INTO audit.silver_load_log (
                run_id, target_table, attempt_id, load_start_utc, load_end_utc, rows_loaded, status
            )
            SELECT @run_id, @target_table, @attempt_id, @load_start_utc, @load_end_utc, @rows_loaded, 'succeeded'
            UNION ALL
            SELECT @run_id, 'silver.sales_rejects', @attempt_id, @load_start_utc, @load_end_utc, @rejected_rows, 'succeeded'
            WHERE @load_order = 3;

            SET @load_order += 1;
        END;

        SET @target_table = @procedure_target;
        SET @load_start_utc = @run_start_utc;
        SET @load_end_utc = SYSUTCDATETIME();
        IF @load_end_utc <= @run_start_utc
            SET @load_end_utc = DATEADD(microsecond, 1, @run_start_utc);

        INSERT INTO audit.silver_load_log (
            run_id, target_table, attempt_id, load_start_utc, load_end_utc, status
        )
        VALUES (@run_id, @procedure_target, @attempt_id, @run_start_utc, @load_end_utc, 'succeeded');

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
            INSERT INTO audit.silver_load_log (
                run_id, target_table, attempt_id, load_start_utc, load_end_utc, status, error_message
            )
            SELECT @run_id, @procedure_target, @attempt_id, @run_start_utc, @load_end_utc, 'failed', @error_message
            UNION ALL
            SELECT @run_id, @target_table, @attempt_id, @load_start_utc, @load_end_utc, 'failed', @error_message
            WHERE @target_table <> @procedure_target;
        END TRY
        BEGIN CATCH
            SET @logging_error = ERROR_MESSAGE();
            IF @@TRANCOUNT > 0
                ROLLBACK TRANSACTION;

            SET @full_error = N'Silver load failed. ' + REPLACE(CAST(@error_message AS nvarchar(max)), N'%', N'%%')
                + N' Failure logging also failed. ' + REPLACE(CAST(@logging_error AS nvarchar(max)), N'%', N'%%');
            -- Keep text from both errors if the combined message exceeds the THROW limit.
            SET @combined_error = CASE WHEN DATALENGTH(@full_error) <= 4096 THEN @full_error
                ELSE N'Silver load failed. ' + REPLACE(LEFT(@error_message, 490), N'%', N'%%')
                    + N' Failure logging also failed. ' + REPLACE(LEFT(@logging_error, 490), N'%', N'%%')
                END;
            THROW 50005, @combined_error, 1;
        END CATCH;

        THROW;
    END CATCH;
END;
