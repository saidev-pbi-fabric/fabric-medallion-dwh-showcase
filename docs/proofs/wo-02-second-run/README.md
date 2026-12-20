# Proof: work order 2, second pipeline run (rerun test)

## 2026-12-06: second run of pl_dwh_full_load, about 13 minutes after the first
Saidev ran the 3 queries of sql/03_bronze/check_first_run_readonly.sql and pasted the results (text). All match the expected rerun result.

1. Row counts: identical to the first run (18494, 397, 60398, 18484, 18484, 37). The load empties each table first, so the data does not double.
2. Load log: 12 rows, 6 for run 2f53b7bb (13:40 UTC) and 6 for run 457e5276 (13:53 UTC), all succeeded, same rows_loaded, no error text.
3. Warnings: 12 rows, 6 for each run, the same counts (11, 4, 2, 200, 19, 20).

Result: a rerun is safe. Bronze keeps the latest load only. The audit tables keep one set of rows for each run.
