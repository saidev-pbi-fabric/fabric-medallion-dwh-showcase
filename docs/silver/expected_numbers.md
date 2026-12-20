# Expected silver numbers (written before the first Fabric run, 2026-12-07)

What: the numbers we expect after silver.load_silver and silver.check_silver run once on the bronze data of 2026-12-07.
Why: a run is only proof if the expected values exist before the run. Compare each line after the run.
Source: docs/silver/bronze_snapshot_2026-12-07.md and docs/profile/profile_facts.json. Marked [derived] where I did the sum.

| Item | Expected | How derived |
| --- | --- | --- |
| silver.crm_cust_info rows | 18484 | [derived] 18494 - 4 null ids - 6 extra rows of 5 repeated ids (11 rows on 5 keys). Verify after the run. |
| silver.crm_prd_info rows | 397 | all rows kept, history rows included |
| silver.crm_sales_details rows | 60398 minus rejects | Codex replay found 0 rejects, so 60398 |
| silver.sales_rejects rows | 0 | Codex replay on the source files; unverified in Fabric |
| silver.erp_cust_az12 rows | 18484 | same as bronze |
| silver.erp_loc_a101 rows | 18484 | same as bronze |
| silver.erp_px_cat_g1v2 rows | 37 | same as bronze |
| Warning: products with no category row | 7 | snapshot |
| Warning: birth dates before 1924-01-01 | 15 | snapshot |
| Future birth dates | 16, all become NULL | snapshot |
| Stop checks | all 0 | the load procedure and checks must pass |
| Products with end date before start (bronze) | 200 -> 0 in silver | the LEAD rule |
