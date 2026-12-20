# Proof: semantic model measure tests (2026-12-10)

What: 28 DAX checks run against the live Direct Lake model sm_dwh_sales, each compared with numbers read from the warehouse with SQL.

Result: ALL 28 CHECKS PASSED. Full output in `test_output_2026-12-10.txt`.

How to repeat: `python tests/06_semantic/test_measures_readonly.py` (needs the Azure CLI signed in).

Notes:
- The first saved run showed 4 failures. All 4 were network timeouts on the first queries ("connection attempt failed"), not wrong numbers. The re-run passed all 23.
- Two expected values in the first draft of the test were my own rounding error for Sales YoY %. The model was right (2013: +179.77%, also confirmed by an independent Codex check).
- One measure (Top 20% Buyers Sales %) failed to parse at first because a variable name clashed with a reserved name. Renamed, re-uploaded, re-tested.
