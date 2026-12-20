/*
What it does:  Read-only check after a full pipeline run. Shows the row count of each bronze table,
               the load log, and the data warnings. Changes nothing.
Prerequisites: pl_dwh_full_load ran once and succeeded.
How to run:    Warehouse editor > New SQL query > paste > Run. Compare each result with the Expected list.
Expected:      Query 1 (row counts): crm_cust_info 18494, crm_prd_info 397, crm_sales_details 60398,
                                     erp_cust_az12 18484, erp_loc_a101 18484, erp_px_cat_g1v2 37.
               Query 2 (load log):   6 rows, all status 'succeeded', rows_loaded equal to query 1.
               Query 3 (warnings):   6 rows: cst_id_null 4, cst_id_duplicate_rows 11, sls_order_dt_invalid 19,
                                     sls_sales_math_mismatch 20, prd_cost_null 2, prd_end_before_start 200.
After a second run: query 1 is the same, query 2 and query 3 show 12 rows with 2 different run_id values (6 each).
Run each query on its own, or select one and press Run.
*/

-- Query 1: row counts
SELECT 'crm_cust_info' AS table_name, COUNT(*) AS row_count FROM bronze.crm_cust_info
UNION ALL SELECT 'crm_prd_info', COUNT(*) FROM bronze.crm_prd_info
UNION ALL SELECT 'crm_sales_details', COUNT(*) FROM bronze.crm_sales_details
UNION ALL SELECT 'erp_cust_az12', COUNT(*) FROM bronze.erp_cust_az12
UNION ALL SELECT 'erp_loc_a101', COUNT(*) FROM bronze.erp_loc_a101
UNION ALL SELECT 'erp_px_cat_g1v2', COUNT(*) FROM bronze.erp_px_cat_g1v2;

-- Query 2: load log
SELECT run_id, config_id, target_table, status, rows_loaded, load_start_utc, load_end_utc, error_message
FROM audit.bronze_load_log
ORDER BY load_start_utc, config_id;

-- Query 3: data warnings
SELECT run_id, check_name, target_table, issue_count, severity
FROM audit.dq_results
ORDER BY check_name, checked_utc;
