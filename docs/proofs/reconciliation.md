# Reconciliation

This chain compares recorded runs and a later readiness sample. It is not one end-to-end run.

| Stage | Recorded result | Evidence |
| --- | --- | --- |
| Source files to bronze | Customer 18,494; product 397; sales 60,398; ERP customer 18,484; location 18,484; category 37. Bronze counts match the CSV counts. | [First bronze run](wo-02-first-run/README.md) |
| Silver | Customer 18,484; product 397; sales 60,398; ERP customer 18,484; location 18,484; category 37. Sales rejects: 0. | [First silver run](silver-first-run/README.md) |
| Gold | Customers 18,485; products 296; dates 1,139; sales 60,398. Gold sales total: 29,356,250. | [First gold run](gold-first-run/README.md) |
| Model and warehouse | Sales rows: 60,398 in each. Sales total: 29,356,250 in each. | [Readiness sample](08_tests/00_readiness.md) |

Silver customer counts differ from bronze. Gold dimensions differ from silver and include unknown rows. These counts should not be treated as equal.

The source sales total in money is UNCONFIRMED. These records do not reconcile it to bronze, silver, or gold. The sales currency is UNCONFIRMED. The readiness sample is not final check evidence.
