# Step 8 readiness notes (read only), 2026-12-14

Source: `scripts/08_tests/01_readiness_readonly.py`, run live 2026-12-14 with the Fabric REST API. Nothing was written or started.

## Found [live]
- Workspace the learning workspace holds every item type the checks need: pipeline `pl_dwh_full_load`, lakehouse `lh_dwh_landing`, warehouse `wh_dwh_medallion`, semantic model `sm_dwh_sales`, report `Sales Review`.
- One schedule: enabled, daily, 03:15, zone Eastern Standard Time, from 2026-12-14 to 2027-12-14.
- A scheduled run already fired on 2026-12-14: start 08:15:05 UTC, which is 03:15:05 Eastern (UTC minus 5 hours in December). It completed in 4.4 minutes. This is 5 seconds after 03:15, inside the approved 5 minute tolerance. It is NOT Step 8 evidence: it ran before the Step 8 clean run and is not bound to the final fingerprint. It does show that the trigger works.
- Recent run durations: 2.5 to 4.4 minutes (10 runs listed, 9 on 2026-12-14, all Completed). Planning figure for capture windows: about 5 minutes per run.

## Part 2: SQL and model access [live, 2026-12-14]
- SQL read of gold works. Row counts: fact_sales 60398, dim_customers 18485, dim_products 296, dim_date 1139. Sum of sales amount in fact_sales: 29356250.
- Model query works through the Power BI REST route (`scripts/08_tests/02_model_readiness_readonly.py`). With no filter the model returns 60398 rows in Sales, Sales 29356250, Orders 27659, Buyers 18484. The row count and the Sales total equal the SQL values. This is a readiness sample only, not check 5 evidence.
- The three YoY measures return blank with no year filter, as expected. They need the year filter states A, B and C.
- Note: the FabricIQ MCP query tool returned no rows for these queries, so the REST route is the one we use.

## Not yet checked
- Landing file listing and fingerprints (check 1).
- Both alert destinations were proven on 2026-12-14 (runs d3b6fbf6 and cd60a892), but the alert fields must be re-captured in the Step 8 drill.

## Needs Saidev
- Approve the baselines, the activity contract and the drill fixture basis.
- Confirm himself as scratch custodian (done in chat 2026-12-14, owner answer 6).

## Effect on the plan
- The 09:30 schedule rehearsal adds little: the 03:15 trigger already fired correctly today. Claude recommends skipping it and avoiding a schedule write. Saidev decides.
