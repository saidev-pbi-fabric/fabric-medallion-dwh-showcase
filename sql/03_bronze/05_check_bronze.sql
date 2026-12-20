/*
What it does:  Counts six bronze data quality issues and records warning counts.
Prerequisites: The bronze tables are loaded and audit.dq_results exists.
How to run:    Deploy in the Warehouse SQL editor. Call after bronze.load_bronze
               succeeds, using the same pipeline run ID.
Expected:      Six warning rows per run, including zero counts when applicable.
               A retry refreshes the six results. Issue counts never raise errors.
*/

CREATE OR ALTER PROCEDURE bronze.check_bronze
    @run_id varchar(64)
AS
BEGIN
    SET NOCOUNT ON;

    DECLARE @checked_utc datetime2(6) = GETUTCDATE();

    BEGIN TRANSACTION;

    DELETE FROM audit.dq_results
    WHERE run_id = @run_id AND layer = 'bronze';

    INSERT INTO audit.dq_results (
        run_id, layer, check_name, target_table, issue_count, severity, checked_utc
    )
    SELECT @run_id, 'bronze', checks.check_name, checks.target_table,
           checks.issue_count, 'warning', @checked_utc
    FROM (
        -- profile_facts.json tables.crm_cust_info.pk_nulls (4)
        SELECT 'cst_id_null' AS check_name, 'bronze.crm_cust_info' AS target_table,
               COUNT(*) AS issue_count
        FROM bronze.crm_cust_info
        WHERE cst_id IS NULL

        UNION ALL

        -- tables.crm_cust_info.pk_duplicate_rows (11, all rows in each duplicate group)
        SELECT 'cst_id_duplicate_rows', 'bronze.crm_cust_info', COALESCE(SUM(group_rows), 0)
        FROM (
            SELECT COUNT(*) AS group_rows
            FROM bronze.crm_cust_info
            WHERE cst_id IS NOT NULL
            GROUP BY cst_id
            HAVING COUNT(*) > 1
        ) AS duplicates

        UNION ALL

        -- checks.sls_order_dt_invalid.invalid_total (19)
        SELECT 'sls_order_dt_invalid', 'bronze.crm_sales_details', COUNT(*)
        FROM bronze.crm_sales_details
        WHERE sls_order_dt IS NOT NULL
          AND (sls_order_dt NOT BETWEEN 10000101 AND 99991231
               OR TRY_CONVERT(date, CONVERT(varchar(11), sls_order_dt), 112) IS NULL)

        UNION ALL

        -- checks.sales_math.complete_rows_where_sales_not_equal_qty_x_price (20)
        SELECT 'sls_sales_math_mismatch', 'bronze.crm_sales_details', COUNT(*)
        FROM bronze.crm_sales_details
        WHERE sls_sales <> CAST(sls_quantity AS bigint) * sls_price

        UNION ALL

        -- checks.product.cost_null (2)
        SELECT 'prd_cost_null', 'bronze.crm_prd_info', COUNT(*)
        FROM bronze.crm_prd_info
        WHERE prd_cost IS NULL

        UNION ALL

        -- checks.product.end_before_start (200)
        SELECT 'prd_end_before_start', 'bronze.crm_prd_info', COUNT(*)
        FROM bronze.crm_prd_info
        WHERE prd_end_dt < prd_start_dt
    ) AS checks;

    COMMIT TRANSACTION;
END;
