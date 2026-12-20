# Proof: work order 2, Step C (bronze tables)

## 2026-12-06: script 03 run in the Warehouse editor
Run message (text from Saidev): 6 statements, no errors, total duration 1.7 seconds.

Screenshot removed from the public copy because it showed the private workspace.

The Explorer shows bronze.crm_cust_info with 7 columns: cst_id (int), cst_key, cst_firstname, cst_lastname, cst_marital_status, cst_gndr (all varchar(50)) and cst_create_date (date). All allow null. A test SELECT returned 7 columns and 0 rows, so the table exists and is empty.

Not yet checked: the other 5 bronze tables and the 2 audit log tables (batched check pending, Saidev request to save tokens).

## 2026-12-06: batched check, all 9 tables
Saidev ran sql/03_bronze/check_setup_readonly.sql (text result pasted). Result matches the expected list exactly: audit.bronze_load_log 8 columns, audit.dq_results 7, audit.load_config 14, bronze.crm_cust_info 7, crm_prd_info 7, crm_sales_details 9, erp_cust_az12 3, erp_loc_a101 2, erp_px_cat_g1v2 4. Steps A, B and C are done.
