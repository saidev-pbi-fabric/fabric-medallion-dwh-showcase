/*
Checks the current silver snapshot and returns the category and early birth date exceptions.
Deploy scripts 01 and 02 and create audit.dq_results before deploying this procedure.
Call silver.check_silver outside a transaction with the successful load's pipeline run ID.
The pipeline enforces one run at a time across bronze, silver load, and silver checks.
The started marker is a best-effort guard. With Warehouse snapshot isolation, a conflicting
concurrent write to the same table fails. An unfinished attempt for another run ID blocks
the call. After confirming an interrupted run ended, retry its run ID to close its marker.
Each completed check appends counts, including zeros. Positive error counts commit the
results and mark the attempt failed before raising an error. Execution errors roll back
the results, append a failure event, and rethrow.

To read the latest checker attempt for a run, supply @run_id and run this query.
The attempt start is also the checked_utc of its results. A pass and any check counts
require a match to the current committed load attempt. An earlier or unlinked pass
appears as not_current. A failure with no results shows its error and NULL check columns.

;WITH latest_check AS (
    SELECT TOP (1) run_id, attempt_id, load_attempt_id, load_start_utc, status, error_message
    FROM audit.silver_load_log
    WHERE run_id = @run_id AND target_table = 'silver.check_silver'
    ORDER BY load_start_utc DESC, load_end_utc DESC
), current_load AS (
    SELECT TOP (1) attempt_id
    FROM audit.silver_load_log
    WHERE target_table = 'silver.load_silver' AND status = 'succeeded'
    ORDER BY load_end_utc DESC, load_start_utc DESC
)
SELECT attempt.run_id, attempt.attempt_id, attempt.load_attempt_id,
       attempt.load_start_utc AS checked_utc,
       CASE WHEN attempt.status = 'succeeded' AND current_load.attempt_id IS NULL
            THEN 'not_current' ELSE attempt.status END AS status,
       attempt.error_message,
       result.check_name, result.target_table, result.issue_count, result.severity
FROM latest_check AS attempt
LEFT JOIN current_load ON current_load.attempt_id = attempt.load_attempt_id
LEFT JOIN audit.dq_results AS result
    ON result.run_id = attempt.run_id AND result.layer = 'silver'
   AND result.checked_utc = attempt.load_start_utc
   AND current_load.attempt_id IS NOT NULL
ORDER BY result.check_name, result.target_table;
*/

CREATE OR ALTER PROCEDURE silver.check_silver
    @run_id varchar(64)
AS
BEGIN
    SET NOCOUNT ON;

    IF NULLIF(TRIM(@run_id), '') IS NULL
        THROW 50006, 'Supply the pipeline run ID to silver.check_silver.', 1;

    IF @@TRANCOUNT > 0
        THROW 50008, 'Call silver.check_silver outside a transaction.', 1;

    SET IMPLICIT_TRANSACTIONS OFF;

    DECLARE @attempt_id uniqueidentifier = NEWID();
    DECLARE @procedure_target varchar(257) = 'silver.check_silver';
    DECLARE @checked_utc datetime2(6) = SYSUTCDATETIME();
    DECLARE @load_attempt_id uniqueidentifier, @current_load_attempt_id uniqueidentifier;
    DECLARE @load_status varchar(32), @load_date date;
    DECLARE @same_day_product_groups int;
    DECLARE @previous_event_utc datetime2(6), @check_end_utc datetime2(6);
    DECLARE @early_birth_cutoff date = '19240101';
    DECLARE @has_errors bit = 0;
    DECLARE @check_error nvarchar(4000), @logging_error nvarchar(4000), @combined_error nvarchar(2048);
    DECLARE @full_error nvarchar(max);

    -- Keep retries ordered, including against check results written before attempt IDs.
    SELECT @previous_event_utc = MAX(event_utc)
    FROM (
        SELECT MAX(load_end_utc) AS event_utc
        FROM audit.silver_load_log WHERE run_id = @run_id
        UNION ALL
        SELECT MAX(checked_utc)
        FROM audit.dq_results WHERE run_id = @run_id AND layer = 'silver'
    ) AS prior_events;

    IF @checked_utc <= @previous_event_utc
        SET @checked_utc = DATEADD(microsecond, 1, @previous_event_utc);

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
               @attempt_id AS attempt_id, (
                   SELECT TOP (1) attempt_id
                   FROM audit.silver_load_log
                   WHERE run_id = @run_id AND target_table = 'silver.load_silver'
                   ORDER BY load_start_utc DESC, load_end_utc DESC
               ) AS load_attempt_id, @checked_utc AS load_start_utc,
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
    SELECT run_id, target_table, attempt_id, load_attempt_id, load_start_utc, @checked_utc, status, error_message
    FROM attempt_events
    WHERE NOT EXISTS (SELECT 1 FROM open_attempts WHERE run_id <> @run_id);

    IF NOT EXISTS (
        SELECT 1 FROM audit.silver_load_log
        WHERE run_id = @run_id AND target_table = @procedure_target AND attempt_id = @attempt_id
    )
        THROW 50009, 'Another silver run has an unfinished attempt.', 1;

    BEGIN TRY
        BEGIN TRANSACTION;

        -- Pick the latest attempt first, even if it failed or is unfinished.
        SELECT TOP (1) @load_attempt_id = attempt_id, @load_status = status,
                       @load_date = CAST(load_start_utc AS date)
        FROM audit.silver_load_log
        WHERE run_id = @run_id AND target_table = 'silver.load_silver'
        ORDER BY load_start_utc DESC, load_end_utc DESC;

        IF @load_status = 'failed'
            THROW 50011, 'The latest silver load attempt for this run ID failed. See audit.silver_load_log.', 1;

        IF @load_attempt_id IS NULL OR @load_status <> 'succeeded'
            THROW 50011, 'This run ID requires a completed, successful silver load attempt with an attempt ID.', 1;

        -- The procedure success identifies the snapshot committed by the loader.
        SELECT TOP (1) @current_load_attempt_id = attempt_id
        FROM audit.silver_load_log
        WHERE target_table = 'silver.load_silver' AND status = 'succeeded'
        ORDER BY load_end_utc DESC, load_start_utc DESC;

        IF @current_load_attempt_id IS NULL OR @current_load_attempt_id <> @load_attempt_id
            THROW 50011, 'The latest silver load attempt for this run ID does not own the current silver data.', 1;

        -- Count source-key/day groups before reading the loaded product history.
        SELECT @same_day_product_groups = COUNT(*)
        FROM (
            SELECT prd_key, CAST(prd_start_dt AS date) AS start_date
            FROM bronze.crm_prd_info
            WHERE prd_start_dt IS NOT NULL
            GROUP BY prd_key, CAST(prd_start_dt AS date)
            HAVING COUNT(*) > 1
        ) AS same_day_starts;

        -- DATALENGTH detects trailing spaces that string equality can ignore.
        ;WITH latest_customer AS (
            SELECT cst_id, MAX(cst_create_date) AS cst_create_date
            FROM bronze.crm_cust_info
            WHERE cst_id IS NOT NULL
            GROUP BY cst_id
        ), expected_product AS (
            SELECT prd_id, REPLACE(LEFT(prd_key, 5), '-', '_') AS cat_id,
                   SUBSTRING(prd_key, 7, LEN(prd_key)) AS prd_key,
                   ISNULL(prd_cost, 0) AS prd_cost,
                   CAST(prd_start_dt AS date) AS prd_start_dt,
                   DATEADD(day, -1, CAST(LEAD(prd_start_dt) OVER (
                       PARTITION BY prd_key ORDER BY prd_start_dt, prd_id
                   ) AS date)) AS prd_end_dt
            FROM bronze.crm_prd_info
        ), missing_category AS (
            SELECT id, cat, subcat, maintenance FROM bronze.erp_px_cat_g1v2
            EXCEPT
            SELECT id, cat, subcat, maintenance FROM silver.erp_px_cat_g1v2
        ), unexpected_category AS (
            SELECT id, cat, subcat, maintenance FROM silver.erp_px_cat_g1v2
            EXCEPT
            SELECT id, cat, subcat, maintenance FROM bronze.erp_px_cat_g1v2
        ), sales_due_date_sources AS (
            SELECT sls_ord_num, sls_prd_key, sls_cust_id, sls_due_dt, 1 AS expected_rows
            FROM bronze.crm_sales_details
            UNION ALL
            SELECT sls_ord_num, sls_prd_key, sls_cust_id, sls_due_dt, -1
            FROM silver.sales_rejects
            WHERE run_id = @run_id
        ), expected_sales_due_dates AS (
            SELECT sls_ord_num, sls_prd_key, sls_cust_id, sls_due_dt AS raw_due_date, expected_rows,
                   CASE WHEN sls_due_dt BETWEEN 10000000 AND 99999999
                        THEN TRY_CONVERT(date, CONVERT(varchar(11), sls_due_dt), 112) END AS due_date
            FROM sales_due_date_sources
        ), sales_due_date_counts AS (
            -- Subtract rejects and compare counts by sale key and converted date.
            SELECT sls_ord_num, sls_prd_key, sls_cust_id, due_date,
                   SUM(CAST(expected_rows AS bigint)) AS expected_rows,
                   SUM(CAST(silver_rows AS bigint)) AS silver_rows
            FROM (
                SELECT sls_ord_num, sls_prd_key, sls_cust_id, due_date, expected_rows, 0 AS silver_rows
                FROM expected_sales_due_dates
                UNION ALL
                SELECT sls_ord_num, sls_prd_key, sls_cust_id, sls_due_dt, 0, 1
                FROM silver.crm_sales_details
            ) AS sales_dates
            GROUP BY sls_ord_num, sls_prd_key, sls_cust_id, due_date
        ), sales_reject_count AS (
            SELECT COUNT_BIG(*) AS rejected_rows
            FROM silver.sales_rejects
            WHERE run_id = @run_id
        ), logged_sales_reject_count AS (
            SELECT COUNT_BIG(*) AS log_rows, MAX(rows_loaded) AS logged_rows
            FROM audit.silver_load_log
            WHERE run_id = @run_id AND attempt_id = @load_attempt_id
              AND target_table = 'silver.sales_rejects' AND status = 'succeeded'
        ), birth_dates AS (
            SELECT CASE WHEN cid LIKE 'NAS%' THEN SUBSTRING(cid, 4, LEN(cid)) ELSE cid END AS cid,
                   CASE WHEN bdate > @load_date THEN NULL ELSE bdate END AS bdate, 1 AS row_delta
            FROM bronze.erp_cust_az12
            UNION ALL
            SELECT cid, bdate, -1 FROM silver.erp_cust_az12
        ), countries AS (
            SELECT REPLACE(cid, '-', '') AS cid,
                   CASE
                       WHEN TRIM(cntry) = 'DE' THEN 'Germany'
                       WHEN TRIM(cntry) IN ('US', 'USA') THEN 'United States'
                       WHEN NULLIF(TRIM(cntry), '') IS NULL THEN 'n/a'
                       ELSE TRIM(cntry)
                   END AS cntry, 1 AS row_delta
            FROM bronze.erp_loc_a101
            UNION ALL
            SELECT cid, cntry, -1 FROM silver.erp_loc_a101
        )
        INSERT INTO audit.dq_results (
            run_id, layer, check_name, target_table, issue_count, severity, checked_utc
        )
        SELECT @run_id, 'silver', checks.check_name, checks.target_table,
               checks.issue_count, checks.severity, @checked_utc
        FROM (
            SELECT 'cst_id_null_or_duplicate' AS check_name, 'silver.crm_cust_info' AS target_table,
                   COUNT(*) AS issue_count, 'error' AS severity
            FROM (
                SELECT 1 AS issue
                FROM silver.crm_cust_info
                GROUP BY cst_id
                HAVING cst_id IS NULL OR COUNT(*) > 1
            ) AS invalid_keys

            UNION ALL

            SELECT 'cst_text_untrimmed', 'silver.crm_cust_info',
                   COUNT(*), 'error'
            FROM silver.crm_cust_info
            WHERE DATALENGTH(cst_firstname) <> DATALENGTH(TRIM(cst_firstname))
               OR DATALENGTH(cst_lastname) <> DATALENGTH(TRIM(cst_lastname))

            UNION ALL

            SELECT 'cst_key_untrimmed', 'silver.crm_cust_info',
                   COUNT(*), 'warning'
            FROM silver.crm_cust_info
            WHERE DATALENGTH(cst_key) <> DATALENGTH(TRIM(cst_key))

            UNION ALL

            SELECT 'cst_marital_status_invalid', 'silver.crm_cust_info',
                   COUNT(*), 'error'
            FROM silver.crm_cust_info
            WHERE cst_marital_status IS NULL OR cst_marital_status NOT IN ('Single', 'Married', 'n/a')
               OR DATALENGTH(cst_marital_status) <> DATALENGTH(TRIM(cst_marital_status))

            UNION ALL

            SELECT 'cst_gender_invalid', 'silver.crm_cust_info',
                   COUNT(*), 'error'
            FROM silver.crm_cust_info
            WHERE cst_gndr IS NULL OR cst_gndr NOT IN ('Female', 'Male', 'n/a')
               OR DATALENGTH(cst_gndr) <> DATALENGTH(TRIM(cst_gndr))

            UNION ALL

            SELECT 'cst_latest_date_mismatch', 'silver.crm_cust_info',
                   COUNT(*), 'error'
            FROM latest_customer AS source
            FULL OUTER JOIN silver.crm_cust_info AS target ON target.cst_id = source.cst_id
            WHERE source.cst_id IS NULL OR target.cst_id IS NULL
               OR target.cst_create_date <> source.cst_create_date
               OR (target.cst_create_date IS NULL AND source.cst_create_date IS NOT NULL)
               OR (target.cst_create_date IS NOT NULL AND source.cst_create_date IS NULL)

            UNION ALL

            SELECT 'cst_latest_date_tied', 'bronze.crm_cust_info',
                   COUNT(*), 'warning'
            FROM (
                SELECT source.cst_id
                FROM bronze.crm_cust_info AS source
                JOIN latest_customer AS latest ON latest.cst_id = source.cst_id
                WHERE source.cst_create_date = latest.cst_create_date
                   OR (source.cst_create_date IS NULL AND latest.cst_create_date IS NULL)
                GROUP BY source.cst_id
                HAVING COUNT(*) > 1
            ) AS tied_customers

            UNION ALL

            SELECT 'prd_id_null_or_duplicate', 'silver.crm_prd_info',
                   COUNT(*), 'error'
            FROM (
                SELECT 1 AS issue
                FROM silver.crm_prd_info
                GROUP BY prd_id
                HAVING prd_id IS NULL OR COUNT(*) > 1
            ) AS invalid_keys

            UNION ALL

            SELECT 'prd_key_or_category_id_blank', 'silver.crm_prd_info',
                   COUNT(*), 'error'
            FROM silver.crm_prd_info
            WHERE NULLIF(TRIM(prd_key), '') IS NULL OR NULLIF(TRIM(cat_id), '') IS NULL

            UNION ALL

            SELECT 'prd_name_untrimmed', 'silver.crm_prd_info',
                   COUNT(*), 'warning'
            FROM silver.crm_prd_info
            WHERE DATALENGTH(prd_nm) <> DATALENGTH(TRIM(prd_nm))

            UNION ALL

            SELECT 'prd_cost_invalid', 'silver.crm_prd_info',
                   COUNT(*), 'error'
            FROM silver.crm_prd_info
            WHERE prd_cost IS NULL OR prd_cost < 0

            UNION ALL

            SELECT 'prd_line_invalid', 'silver.crm_prd_info',
                   COUNT(*), 'error'
            FROM silver.crm_prd_info
            WHERE prd_line IS NULL OR prd_line NOT IN ('Mountain', 'Road', 'Other Sales', 'Touring', 'n/a')
               OR DATALENGTH(prd_line) <> DATALENGTH(TRIM(prd_line))

            UNION ALL

            SELECT 'prd_date_order_invalid', 'silver.crm_prd_info',
                   COUNT(*), 'error'
            FROM silver.crm_prd_info
            WHERE prd_start_dt IS NULL OR prd_end_dt < prd_start_dt

            UNION ALL

            SELECT 'prd_same_day_version_start', 'bronze.crm_prd_info',
                   @same_day_product_groups, 'warning'

            UNION ALL

            SELECT 'prd_source_mapping_mismatch', 'silver.crm_prd_info',
                   COUNT(*), 'error'
            FROM expected_product AS source
            FULL OUTER JOIN silver.crm_prd_info AS target ON target.prd_id = source.prd_id
            WHERE source.prd_id IS NULL OR target.prd_id IS NULL
               OR target.cat_id <> source.cat_id OR target.prd_key <> source.prd_key
               OR target.prd_cost <> source.prd_cost
               OR target.prd_start_dt <> source.prd_start_dt
               OR target.prd_end_dt <> source.prd_end_dt
               OR (target.prd_end_dt IS NULL AND source.prd_end_dt IS NOT NULL)
               OR (target.prd_end_dt IS NOT NULL AND source.prd_end_dt IS NULL)

            UNION ALL

            SELECT 'prd_category_missing', 'silver.crm_prd_info',
                   COUNT(*), 'warning'
            FROM silver.crm_prd_info AS product
            WHERE NOT EXISTS (
                SELECT 1 FROM silver.erp_px_cat_g1v2 AS category WHERE category.id = product.cat_id
            )

            UNION ALL

            SELECT 'sls_order_product_key_null_or_duplicate', 'silver.crm_sales_details',
                   COUNT(*), 'error'
            FROM (
                SELECT 1 AS issue
                FROM silver.crm_sales_details
                GROUP BY sls_ord_num, sls_prd_key
                HAVING NULLIF(TRIM(sls_ord_num), '') IS NULL
                    OR NULLIF(TRIM(sls_prd_key), '') IS NULL OR COUNT(*) > 1
            ) AS invalid_keys

            UNION ALL

            SELECT 'sls_product_key_missing', 'silver.crm_sales_details',
                   COUNT(*), 'error'
            FROM silver.crm_sales_details AS sale
            WHERE NOT EXISTS (
                SELECT 1 FROM silver.crm_prd_info AS product WHERE product.prd_key = sale.sls_prd_key
            )

            UNION ALL

            SELECT 'sls_customer_key_missing', 'silver.crm_sales_details',
                   COUNT(*), 'error'
            FROM silver.crm_sales_details AS sale
            WHERE NOT EXISTS (
                SELECT 1 FROM silver.crm_cust_info AS customer WHERE customer.cst_id = sale.sls_cust_id
            )

            UNION ALL

            SELECT 'sls_due_date_invalid_in_bronze', 'bronze.crm_sales_details',
                   COUNT(*), 'warning'
            FROM expected_sales_due_dates
            WHERE expected_rows = 1 AND raw_due_date IS NOT NULL AND due_date IS NULL

            UNION ALL

            SELECT 'sls_due_date_mismatch', 'silver.crm_sales_details',
                   COALESCE(SUM(ABS(expected_rows - silver_rows)), 0), 'error'
            FROM sales_due_date_counts

            UNION ALL

            SELECT 'sls_date_order_invalid', 'silver.crm_sales_details',
                   COUNT(*), 'error'
            FROM silver.crm_sales_details
            WHERE sls_order_dt > sls_ship_dt OR sls_order_dt > sls_due_dt

            UNION ALL

            SELECT 'sls_amount_invalid', 'silver.crm_sales_details',
                   COUNT(*), 'error'
            FROM silver.crm_sales_details
            WHERE sls_sales IS NULL OR sls_quantity IS NULL OR sls_price IS NULL
               OR sls_sales <= 0 OR sls_quantity <= 0 OR sls_price <= 0
               OR sls_sales <> CAST(sls_quantity AS bigint) * sls_price

            UNION ALL

            SELECT 'sls_rejected_rows', 'silver.sales_rejects',
                   rejected_rows, 'warning'
            FROM sales_reject_count

            UNION ALL

            SELECT 'sls_reject_count_load_log_mismatch', 'silver.sales_rejects',
                   CASE WHEN log_rows = 1 AND logged_rows = rejected_rows THEN 0 ELSE 1 END, 'error'
            FROM sales_reject_count
            CROSS JOIN logged_sales_reject_count

            UNION ALL

            SELECT 'erp_customer_id_null_or_duplicate', 'silver.erp_cust_az12',
                   COUNT(*), 'error'
            FROM (
                SELECT 1 AS issue
                FROM silver.erp_cust_az12
                GROUP BY cid
                HAVING NULLIF(TRIM(cid), '') IS NULL OR COUNT(*) > 1
            ) AS invalid_keys

            UNION ALL

            SELECT 'erp_customer_key_missing', 'silver.erp_cust_az12',
                   COUNT(*), 'error'
            FROM silver.erp_cust_az12 AS erp
            WHERE erp.cid LIKE 'NAS%' OR NOT EXISTS (
                SELECT 1 FROM silver.crm_cust_info AS crm WHERE crm.cst_key = erp.cid
            )

            UNION ALL

            SELECT 'erp_birth_date_future', 'silver.erp_cust_az12',
                   COUNT(*), 'error'
            FROM silver.erp_cust_az12
            WHERE bdate > @load_date

            UNION ALL

            SELECT 'erp_birth_date_source_mismatch', 'silver.erp_cust_az12',
                   COALESCE(SUM(ABS(row_delta)), 0), 'error'
            FROM (
                SELECT SUM(CAST(row_delta AS bigint)) AS row_delta
                FROM birth_dates
                GROUP BY cid COLLATE Latin1_General_100_BIN2_UTF8, DATALENGTH(cid), bdate
            ) AS birth_date_counts

            UNION ALL

            SELECT 'erp_birth_date_before_1924', 'silver.erp_cust_az12',
                   COUNT(*), 'warning'
            FROM silver.erp_cust_az12
            WHERE bdate < @early_birth_cutoff

            UNION ALL

            SELECT 'erp_gender_invalid', 'silver.erp_cust_az12',
                   COUNT(*), 'error'
            FROM silver.erp_cust_az12
            WHERE gen IS NULL OR gen NOT IN ('Female', 'Male', 'n/a')
               OR DATALENGTH(gen) <> DATALENGTH(TRIM(gen))

            UNION ALL

            SELECT 'erp_location_id_null_or_duplicate', 'silver.erp_loc_a101',
                   COUNT(*), 'error'
            FROM (
                SELECT 1 AS issue
                FROM silver.erp_loc_a101
                GROUP BY cid
                HAVING NULLIF(TRIM(cid), '') IS NULL OR COUNT(*) > 1
            ) AS invalid_keys

            UNION ALL

            SELECT 'erp_location_customer_key_missing', 'silver.erp_loc_a101',
                   COUNT(*), 'error'
            FROM silver.erp_loc_a101 AS erp
            WHERE erp.cid LIKE '%-%' OR NOT EXISTS (
                SELECT 1 FROM silver.crm_cust_info AS crm WHERE crm.cst_key = erp.cid
            )

            UNION ALL

            SELECT 'erp_country_invalid', 'silver.erp_loc_a101',
                   COUNT(*), 'error'
            FROM silver.erp_loc_a101
            WHERE NULLIF(TRIM(cntry), '') IS NULL OR cntry IN ('US', 'USA', 'DE')
               OR DATALENGTH(cntry) <> DATALENGTH(TRIM(cntry))

            UNION ALL

            SELECT 'erp_country_source_mismatch', 'silver.erp_loc_a101',
                   COALESCE(SUM(ABS(row_delta)), 0), 'error'
            FROM (
                SELECT SUM(CAST(row_delta AS bigint)) AS row_delta
                FROM countries
                GROUP BY cid COLLATE Latin1_General_100_BIN2_UTF8, DATALENGTH(cid),
                         cntry COLLATE Latin1_General_100_BIN2_UTF8, DATALENGTH(cntry)
            ) AS country_counts

            UNION ALL

            SELECT 'erp_category_id_null_or_duplicate', 'silver.erp_px_cat_g1v2',
                   COUNT(*), 'error'
            FROM (
                SELECT 1 AS issue
                FROM silver.erp_px_cat_g1v2
                GROUP BY id
                HAVING NULLIF(TRIM(id), '') IS NULL OR COUNT(*) > 1
            ) AS invalid_keys

            UNION ALL

            SELECT 'erp_category_text_untrimmed', 'silver.erp_px_cat_g1v2',
                   COUNT(*), 'error'
            FROM silver.erp_px_cat_g1v2
            WHERE DATALENGTH(cat) <> DATALENGTH(TRIM(cat))
               OR DATALENGTH(subcat) <> DATALENGTH(TRIM(subcat))
               OR DATALENGTH(maintenance) <> DATALENGTH(TRIM(maintenance))

            UNION ALL

            SELECT 'erp_maintenance_invalid', 'silver.erp_px_cat_g1v2',
                   COUNT(*), 'error'
            FROM silver.erp_px_cat_g1v2
            WHERE maintenance IS NULL OR maintenance NOT IN ('Yes', 'No')

            UNION ALL

            SELECT 'erp_category_copy_mismatch', 'silver.erp_px_cat_g1v2',
                   COUNT(*), 'error'
            FROM (
                SELECT id FROM missing_category
                UNION ALL
                SELECT id FROM unexpected_category
            ) AS differences

            UNION ALL

            -- Only CRM customers have rows deliberately removed by the cleaning rules.
            SELECT 'bronze_to_silver_row_count_mismatch', 'silver.crm_cust_info',
                   CASE WHEN (SELECT COUNT_BIG(*) FROM bronze.crm_cust_info) =
                        (SELECT COUNT_BIG(*) FROM silver.crm_cust_info)
                        + (SELECT COUNT_BIG(*) FROM bronze.crm_cust_info WHERE cst_id IS NULL)
                        + ((SELECT COUNT_BIG(*) FROM bronze.crm_cust_info WHERE cst_id IS NOT NULL)
                           - (SELECT COUNT_BIG(*) FROM latest_customer))
                        THEN 0 ELSE 1 END, 'error'

            UNION ALL

            SELECT 'bronze_to_silver_row_count_mismatch', 'silver.crm_prd_info',
                   CASE WHEN (SELECT COUNT_BIG(*) FROM bronze.crm_prd_info) =
                        (SELECT COUNT_BIG(*) FROM silver.crm_prd_info) THEN 0 ELSE 1 END, 'error'

            UNION ALL

            SELECT 'bronze_to_silver_row_count_mismatch', 'silver.crm_sales_details',
                   CASE WHEN (SELECT COUNT_BIG(*) FROM bronze.crm_sales_details) =
                        (SELECT COUNT_BIG(*) FROM silver.crm_sales_details) + rejected_rows
                        THEN 0 ELSE 1 END, 'error'
            FROM sales_reject_count

            UNION ALL

            SELECT 'bronze_to_silver_row_count_mismatch', 'silver.erp_cust_az12',
                   CASE WHEN (SELECT COUNT_BIG(*) FROM bronze.erp_cust_az12) =
                        (SELECT COUNT_BIG(*) FROM silver.erp_cust_az12) THEN 0 ELSE 1 END, 'error'

            UNION ALL

            SELECT 'bronze_to_silver_row_count_mismatch', 'silver.erp_loc_a101',
                   CASE WHEN (SELECT COUNT_BIG(*) FROM bronze.erp_loc_a101) =
                        (SELECT COUNT_BIG(*) FROM silver.erp_loc_a101) THEN 0 ELSE 1 END, 'error'

            UNION ALL

            SELECT 'bronze_to_silver_row_count_mismatch', 'silver.erp_px_cat_g1v2',
                   CASE WHEN (SELECT COUNT_BIG(*) FROM bronze.erp_px_cat_g1v2) =
                        (SELECT COUNT_BIG(*) FROM silver.erp_px_cat_g1v2) THEN 0 ELSE 1 END, 'error'
        ) AS checks;

        IF EXISTS (
            SELECT 1 FROM audit.dq_results
            WHERE run_id = @run_id AND layer = 'silver' AND checked_utc = @checked_utc
              AND severity = 'error' AND issue_count > 0
        )
            SET @has_errors = 1;

        SELECT prd_id, prd_key, cat_id
        FROM silver.crm_prd_info AS product
        WHERE NOT EXISTS (
            SELECT 1 FROM silver.erp_px_cat_g1v2 AS category WHERE category.id = product.cat_id
        )
        ORDER BY prd_id;

        SELECT cid, bdate
        FROM silver.erp_cust_az12
        WHERE bdate < @early_birth_cutoff
        ORDER BY cid;

        SET @check_end_utc = SYSUTCDATETIME();
        IF @check_end_utc <= @checked_utc
            SET @check_end_utc = DATEADD(microsecond, 1, @checked_utc);

        INSERT INTO audit.silver_load_log (
            run_id, target_table, attempt_id, load_attempt_id, load_start_utc, load_end_utc, status, error_message
        )
        VALUES (
            @run_id, @procedure_target, @attempt_id, @load_attempt_id, @checked_utc, @check_end_utc,
            CASE WHEN @has_errors = 1 THEN 'failed' ELSE 'succeeded' END,
            CASE WHEN @has_errors = 1 THEN 'Silver quality checks failed. See audit.dq_results.' END
        );

        COMMIT TRANSACTION;
    END TRY
    BEGIN CATCH
        SET @check_error = ERROR_MESSAGE();
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;

        BEGIN TRY
            SET @check_end_utc = SYSUTCDATETIME();
            IF @check_end_utc <= @checked_utc
                SET @check_end_utc = DATEADD(microsecond, 1, @checked_utc);

            INSERT INTO audit.silver_load_log (
                run_id, target_table, attempt_id, load_attempt_id, load_start_utc, load_end_utc, status, error_message
            )
            VALUES (@run_id, @procedure_target, @attempt_id, @load_attempt_id, @checked_utc, @check_end_utc, 'failed', @check_error);
        END TRY
        BEGIN CATCH
            SET @logging_error = ERROR_MESSAGE();
            SET @full_error = N'Silver check failed. ' + REPLACE(CAST(@check_error AS nvarchar(max)), N'%', N'%%')
                + N' Failure logging also failed. ' + REPLACE(CAST(@logging_error AS nvarchar(max)), N'%', N'%%');
            SET @combined_error = CASE WHEN DATALENGTH(@full_error) <= 4096 THEN @full_error
                ELSE N'Silver check failed. ' + REPLACE(LEFT(@check_error, 490), N'%', N'%%')
                    + N' Failure logging also failed. ' + REPLACE(LEFT(@logging_error, 490), N'%', N'%%')
                END;
            THROW 50010, @combined_error, 1;
        END CATCH;

        THROW;
    END CATCH;

    IF @has_errors = 1
        THROW 50007, 'Silver quality checks failed. See audit.dq_results for counts by run ID.', 1;
END;
