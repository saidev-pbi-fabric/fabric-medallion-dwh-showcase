# Work order 2: Step 3 bronze

Status: BUILT AND RUN 2026-12-06 (proof in docs/proofs/wo-02-first-run). Approved 2026-12-06, Saidev in review: "Plan looks solid and we can proceed with this".

## Goal

Copy the six course CSVs from GitHub into `lh_dwh_landing` and fully reload their raw rows into the `bronze` schema of `wh_dwh_medallion`. Record one load result per file and log data quality warnings while the pipeline continues.

## Facts

Q2 and Q3 put pipeline Copy before the Warehouse load and keep the original filenames in `Files/landing/<source>/<date>/`. Q6 makes bronze quality checks warning-only. The source counts below exclude the header and match `docs/profile/profile_facts.json`.

| Source file | Bronze table | CSV header | Rows |
|---|---|---|---:|
| `source_crm/cust_info.csv` | `bronze.crm_cust_info` | `cst_id,cst_key,cst_firstname,cst_lastname,cst_marital_status,cst_gndr,cst_create_date` | 18,494 |
| `source_crm/prd_info.csv` | `bronze.crm_prd_info` | `prd_id,prd_key,prd_nm,prd_cost,prd_line,prd_start_dt,prd_end_dt` | 397 |
| `source_crm/sales_details.csv` | `bronze.crm_sales_details` | `sls_ord_num,sls_prd_key,sls_cust_id,sls_order_dt,sls_ship_dt,sls_due_dt,sls_sales,sls_quantity,sls_price` | 60,398 |
| `source_erp/CUST_AZ12.csv` | `bronze.erp_cust_az12` | `CID,BDATE,GEN` | 18,484 |
| `source_erp/LOC_A101.csv` | `bronze.erp_loc_a101` | `CID,CNTRY` | 18,484 |
| `source_erp/PX_CAT_G1V2.csv` | `bronze.erp_px_cat_g1v2` | `ID,CAT,SUBCAT,MAINTENANCE` | 37 |

## Who does what

| Codex builds in the repo (build order) | Claude checks in Fabric and on Learn | Saidev clicks in the portal |
|---|---|---|
| 1. Define and seed the proposed `audit.load_config` table. Give each CSV one active row with `source`, `entity`, `file_url`, `landing_path`, `target_table`, `load_type` set to `full`, and `is_active`. | Check the Warehouse DDL and seed method `[check on Learn]`. Verify that each raw GitHub URL resolves with the exact filename casing. | Open the Warehouse SQL editor and run the first config setup with Claude. |
| 2. Draft `pl_dwh_full_load` with `Lookup` > `ForEach` > `Copy`. Read active rows, copy from each GitHub URL to `Files/landing/<source>/<date>/`, and keep the original filename. Use one load date for the run and pass it to bronze. | Check the HTTP and Lakehouse connections, Lookup output, item and date expressions, and activity JSON `[check on Learn]`. Test one file, then verify all six land. | Create the first pipeline and set up its connections. Run the first Copy. |
| 3. Adapt the course DDL for all six nullable bronze tables. Use Warehouse-supported types `[check on Learn]`. Keep sales date fields as integers and use the profile to check the CRM product dates and ERP category ID. | Check text type and width, product date type, and header-to-column mapping `[check on Learn]`. Compare each table with the course DDL and profile. | Run the first bronze table DDL in the Warehouse editor. |
| 4. Write `bronze.load_bronze` to reload targets from the configured OneLake files with `COPY INTO`. Call it after all copies succeed. | Verify the OneLake URL and identity, CSV options, procedure invocation, and truncate/load retry behavior `[check on Learn]`. Test a full load and a rerun. | Run the first bronze load and open its activity output. |
| 5. Write `bronze.check_bronze` to count the issues covered by the silver rules and record warnings in `audit.dq_results` without failing on dirty rows. Run it after the bronze load. | Check the SQL and activity invocation `[check on Learn]`. Verify that four null IDs and 11 rows with duplicate customer IDs are logged and the pipeline continues. | Open the first warning results in the Warehouse. |
| 6. Define the proposed `audit.bronze_load_log` and `audit.dq_results`. Write one load result per file and pipeline run, with target, row count and status. Apply the audit DDL before the first load or check. | Check audit DDL and writes `[check on Learn]`. Verify six load rows for a complete run and that a retry within the same run does not duplicate them. | Open the first run's audit results. |
| 7. Draw the Archify data flow from GitHub through landing, bronze, and the audit tables. | Compare the diagram with the live run. | Use the pipeline canvas to trace the first end-to-end run. |

Build order note (Claude review): the audit tables in row 6 are built second, right after the config table, because the load and the checks write to them.

## Checked on Learn (Claude, 2026-12-06)

- `COPY INTO` in a Fabric Warehouse reads CSV files from OneLake. Path form: `https://onelake.dfs.fabric.microsoft.com/<workspace-id>/<item-id>/Files/...`, with `FILE_TYPE = 'CSV', FIRSTROW = 2` to skip the header. Source: learn.microsoft.com/fabric/data-warehouse/ingest-data
- Without a credential clause, `COPY INTO` reads the source as the user who runs it. The optional `CREDENTIAL = (IDENTITY = 'Workspace Identity')` reads it as the workspace identity instead. Phase 1 uses the default (no workspace identity), so no extra setup.
- `BULK INSERT` is a synonym for `COPY INTO` in a Fabric Warehouse, so the course statement maps closely. Source: learn.microsoft.com/fabric/data-warehouse/guidelines-warehouse-performance
- Still to check before the build: Warehouse data types for the bronze DDL, and the pipeline Lookup and ForEach JSON.

## Files Codex will write after approval

- `sql/03_bronze/01_create_load_config.sql`
- `sql/03_bronze/load_config_seed.csv`
- `fabric/pipelines/pl_dwh_full_load.json`
- `sql/03_bronze/02_create_bronze_tables.sql`
- `sql/03_bronze/03_load_bronze.sql`
- `sql/03_bronze/04_check_bronze.sql`
- `sql/03_bronze/05_create_bronze_audit_tables.sql`
- `docs/diagrams/bronze-data-flow.archify.json`

## Done when

- Each bronze table matches its CSV row count above after a full run and after a rerun.
- The load audit has one row per file for the run. Bronze warnings appear in `audit.dq_results` and the check activity succeeds.
- The Archify data flow diagram exists and matches the pipeline run.

## Open questions for Saidev

1. Should the raw GitHub URLs use the course snapshot commit or follow the upstream branch? ANSWERED 2026-12-06, Saidev: "Yes, fixed copy". The URLs use the course commit `aabd492`, not the branch.
2. Should the landing date use UTC or workspace local time? ANSWERED 2026-12-06, Saidev: "Yes, UTC". Folder dates and all stored times use UTC; local time only in reports later.
3. Which portal steps do you want to do yourself after the first Copy and load? ANSWERED 2026-12-06, Saidev: "Yes, keep all 7". Saidev does the first portal click for all 7 items.
