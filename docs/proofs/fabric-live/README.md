# Proof: the deployed Fabric app reads sm_dwh_sales live (2026-12-20)

Pictures: live-2013-all.png (first view, before any control change), live-compare-90.png (90 days, Compare on), live-australia.png (Country Australia).
Made by scripts/09_app/10_live_app_proof_readonly.mjs against the deployed app. No snapshot file exists in the app.

Quoted output of that script:
- `seconds from open to data on screen: 32.5 | loading text seen: true`
- `PASS: loading text shown first`
- `PASS: 2013 All new buyers 12,521 on screen`
- `PASS: Touring + Helmets 41.1% on screen`
- `PASS: add-on only 826 of 7,500 on screen (90 days, Compare on)`
- `PASS: Australia sales differ from All (16,344,878 vs 4,338,832)`

Row-by-row check of the five live queries against the old snapshot (before the app code, `parity.py` run, saved as scripts/09_app/11_live_snapshot_parity_readonly.py):
`bike_orders: rows live 57 snapshot 57, mismatched 0, PASS`, `pairs 293/293 PASS`, `journeys 313/313 PASS`, `model_totals 38/38 PASS`, `model_totals_year 6/6 PASS`, `ALL PARITY PASS`.
Unit tests in the work copy: `Test Files 21 passed (21), Tests 214 passed (214)` (baseline 210). Build passed.
Deploy result: `components: runtime success, data success, connectors success, staticHosting success`.
