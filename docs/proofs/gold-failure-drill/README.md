# Gold failure drill proof (2026-12-10)

Question: does a failed gold load leave the last good data in place?
Done in `wh_dwh_medallion` through the SQL endpoint tool. Real gold was only read. Approval: Saidev, "yes approve the failure drill on a copy".

## Method
1. Created schema `gold_drill`. Copied the four gold tables into it with CREATE TABLE AS SELECT. Created an empty copy of the log table there.
2. Marked the copy: set first_name = 'DRILL_BASELINE_MARKER' on customer_key 1. A real reload would overwrite this value, so it shows whether the copy was reloaded.
3. Recorded the baseline: dim_customers 18485 rows (key sum 170838369), dim_products 296 (43659), dim_date 1139 (22918161174), fact_sales 60398 (sales total 29356250), 1 marker row, 0 log rows.
4. Deployed a drill copy of `gold.load_gold` (same code, pointed at `gold_drill`). One line added: after the first table is written and logged, THROW error 59999.
5. Ran it with silver run ID `manual-silver-2026-12-07-run1`.

## Result
- The call failed with "Drill: forced error after the first table." as designed.
- After the failure the copy matched the baseline exactly: same row counts, same key sums, and the marker row still present. The truncate and insert of dim_customers was rolled back.
- The drill log held 3 rows: started, failed (whole load), failed (dim_customers). The per-table success row of the rolled back attempt did not survive.
- The real gold log still had its 8 earlier rows. Real gold counts after cleanup: 18485, 296, 1139, 60398, 0 marker rows.
- Cleanup: dropped the drill procedure, 5 tables and the schema. A query for the schema returns 0 rows.

## Limits
- The drill tests the load transaction in the Warehouse. It did not test the check procedure or a failure in the fact table step.
- A first batch with the drops plus a catalog query failed as a whole and dropped nothing. The drops were rerun alone.
