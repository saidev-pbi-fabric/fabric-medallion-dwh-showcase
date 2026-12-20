# Proof: first silver run in Fabric (2026-12-07)

What ran, in order, against wh_dwh_medallion through the SQL endpoint query tool:
1. sql/04_silver/01_create_silver_tables.sql -> 9 tables created (silver.* eight, audit.silver_load_log).
2. sql/04_silver/02_load_silver.sql deployed, then `EXEC silver.load_silver @run_id = 'manual-silver-2026-12-07-run1'`.
3. sql/04_silver/03_check_silver.sql deployed, then `EXEC silver.check_silver` with the same run id.
Commit of the SQL that ran: 25382fc. Expected numbers were written before the run: docs/silver/expected_numbers.md (commit fad680c).

| Item | Expected | Actual [live] |
| --- | --- | --- |
| silver.crm_cust_info rows | 18484 | 18484 |
| silver.crm_prd_info rows | 397 | 397 |
| silver.crm_sales_details rows | 60398 | 60398 |
| silver.sales_rejects rows | 0 | 0 |
| silver.sales_stage rows | 60398 | 60398 |
| silver.erp_cust_az12 rows | 18484 | 18484 |
| silver.erp_loc_a101 rows | 18484 | 18484 |
| silver.erp_px_cat_g1v2 rows | 37 | 37 |
| Products with end date before start | 0 | 0 |
| Future birth dates | 0 | 0 |
| Stop checks failing | 0 | 0 of 37 |
| Warning: products with no category | 7 | 7 (PD-M282, PD-M340, PD-M562, PD-R347, PD-R563, PD-R853, PD-T852, all CO_PE) |
| Warning: birth dates before 1924 | 15 | 15 |
| Other warnings (ties, same-day versions, padded keys, bad due dates) | not predicted | 0 |

Load log for the run: six data tables and silver.sales_rejects "succeeded" with the row counts above, silver.load_silver started then succeeded. Check attempt: succeeded. 45 check rows written (37 error checks, 8 warning checks).

Notes:
- The query tool runs DDL and EXEC on the Warehouse. It returns only the first result set, so check results were read from audit.dq_results in a second call.
- The run was one manual call. The pipeline call comes with the orchestration step.
- 23 sales rows had a wrong total and 12 had a bad price in bronze. The course repair rules fixed all of them, so no row was set aside.
