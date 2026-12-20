# Proof: work order 2, first pipeline run

## 2026-12-06: pl_dwh_full_load, first run, all steps green
Saidev ran sql/03_bronze/check_first_run_readonly.sql and pasted the 3 results (text). Compared with the expected list: all match.

1. Row counts: crm_cust_info 18494, crm_prd_info 397, crm_sales_details 60398, erp_cust_az12 18484, erp_loc_a101 18484, erp_px_cat_g1v2 37. Equal to the CSV row counts.
2. Load log: 6 rows, all status succeeded, rows_loaded equal to the counts above, no error text, load times 2026-12-06 13:40:29 to 13:40:40 UTC.
3. Data warnings (all severity warning): cst_id_duplicate_rows 11, cst_id_null 4, prd_cost_null 2, prd_end_before_start 200, sls_order_dt_invalid 19, sls_sales_math_mismatch 20. Equal to the profile.

Result: the data moved from GitHub to the Lakehouse to the 6 bronze tables with no row lost or changed.
