# Gold first run proof (2026-12-10)

Run in `wh_dwh_medallion` through the SQL endpoint tool, using silver run ID `manual-silver-2026-12-07-run1` (silver load and check both succeeded, read from `audit.silver_load_log`).
Order: scripts 01 (tables), 02 (`gold.load_gold`), 03 (`gold.check_gold`). Expected numbers were written first in `docs/gold/expected_numbers.md`.

| Item | Expected | Actual | Result |
|---|---|---|---|
| gold.dim_customers rows | 18485 | 18485 | match |
| gold.dim_products rows | 296 | 296 | match |
| gold.dim_date rows | 1139 | 1139 (20101229 to 20140209, 1139 distinct keys) | match |
| gold.fact_sales rows | 60398 | 60398 | match |
| Stop: duplicate keys | 0 | 0 | pass |
| Stop: sales with key -1 or NULL | 0 | 0 | pass |
| Stop: row count mismatch | 0 | 0 | pass |
| Stop: sales amount mismatch | 0 | 0 (fact total 29356250) | pass |
| Warning: products with category n/a | 7 | 7 | match |
| Warning: customers missing country or birthdate | 353 | 353 | match |
| NULL order dates kept in fact | 19 | 19 | match |
| Unknown rows (-1) | 1 per dimension | 1 and 1 | match |

Log: `audit.gold_load_log` holds started and succeeded rows for the load, four per-table rows, and one succeeded row for `gold.check_gold`.
Evidence is query output (text), not screenshots. The query results were read live with the SQL endpoint tool.

## Not done yet
- Failure drill on a Warehouse copy (rollback test).
- Procedure text in Fabric was pasted from the repo files; compare sys.sql_modules to the files if in doubt.

## Codex review of commit 0d353e5 (3 findings, all P2)
1. Load commits before stop checks (same pattern as silver, a design choice, kept). Follow-up: consider checks inside the load transaction.
2. Checker uses the latest silver attempt, loader uses the latest successful one. No effect today (latest silver attempt succeeded). Follow-up: align the rule.
3. A retry closes an open attempt without confirming it ended. Same as silver. Follow-up for the pipeline step.
