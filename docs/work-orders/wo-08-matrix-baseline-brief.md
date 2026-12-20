# Work order: independent SQL baselines for the Step 8 measure matrix

Real project practice: build and review as a real project would. Where the course simplifies, say so in the notes file.

Never run bare `python` or `node` and never run an interactive program; write a script file if you need one. You have no `az` login and cannot call Fabric REST: do NOT try to run the queries. Claude runs them. You write them.

Goal: write read-only T-SQL that computes, for the Step 8 matrix in `docs/step8_plan.md` (section "Measure-and-filter matrix"), the expected value of each of the 7 measures in each of the 3 filter states (A: 2013 all countries; B: 2012 all countries; C: 2013 United States). That is 21 expected values. The queries must be INDEPENDENT of the model: do not copy the DAX, derive each value from the gold tables and the plan's formulas. Read the model definition `fabric/sm_dwh_sales.SemanticModel/definition/tables/Sales.tmdl` (and the other table files there) only to learn the measure meaning, the grain, the blank rules and what "current year", "prior year" and the country filter mean. Read the gold table definitions in `sql/05_gold/` for real column names. Never invent a column name.

Write exactly two files and touch nothing else:
1. `sql/08_tests/01_matrix_baseline_readonly.sql`: header comment (what, prerequisites, how to run, expected output), then 3 queries, one per filter state, each returning ONE row with 8 columns: state, sales, orders, buyers, sales_per_order, sales_yoy_pct, orders_yoy_pct, buyers_yoy_pct. The year-over-year columns need the prior year's values for the same country filter and the full calendar year. Return NULL where the model returns blank (zero denominator, no prior year). Use only SELECT. No temp tables, no CREATE, no INSERT, no stored procedure calls. Fabric Warehouse T-SQL.
2. `docs/proofs/08_tests/01_matrix_baseline_notes.md`: per measure, the formula in words, the column names used, the blank rule, the rounding rule (do not round in SQL: Claude compares with a stated tolerance), and every place where the SQL might legitimately differ from the model (for example how buyers are counted when a customer key is missing). List anything you could not establish as an OPEN QUESTION. Do not guess.

Hard rules: no em dashes, no employer names, no workspace ids, no invented numbers, no expected values typed in by hand (the SQL computes them). Finish with a short handoff: what you wrote, what stays open.
