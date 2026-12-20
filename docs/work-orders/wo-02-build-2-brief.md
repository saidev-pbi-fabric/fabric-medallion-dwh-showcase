# Brief for Codex: Step 3 build part 2 (bronze tables, load procedure, checks, pipeline)

Folder: the repo root, branch `feature/03-bronze`. Do not commit. Do not switch branch.
Write ONLY these files:
- `sql/03_bronze/03_create_bronze_tables.sql`
- `sql/03_bronze/04_load_bronze.sql`
- `sql/03_bronze/05_check_bronze.sql`
- `fabric/pipelines/pl_dwh_full_load.README.md` (the pipeline as a build recipe for Saidev to click; see Part D)
Never run bare `python` or `node` or any interactive program. Never create temp folders inside the repo.
No em dashes. No employer, client or colleague names. Every SQL file starts with a header comment:
what it does, prerequisites, how to run, expected output.

Read first: `docs/work-orders/wo-02-step3-bronze.md` (approved plan), `docs/work-orders/wo-02-learn-checks.md`
(Fabric facts, already checked on Learn: use them, do not contradict them), `sql/03_bronze/*.sql`,
`_course/03_scripts/bronze/ddl_bronze.sql` and `proc_load_bronze.sql`, `docs/profile/profile_facts.json`,
`docs/naming_conventions.md`. Use the microsoft-learn MCP tools for any Fabric fact not in the checks file.

## Part A: bronze tables (`03_create_bronze_tables.sql`)
Six tables, the same column names as the course DDL, Fabric types: `varchar(n)` instead of `nvarchar(n)`,
`datetime2(6)` instead of `datetime`. Keep the same widths as the course. Bronze holds raw data:
no keys, no defaults, no cleaning. Idempotent: `IF OBJECT_ID(...) IS NULL CREATE TABLE`.
Check the CSV widths in the profile (max_len) against the course widths; list any column where the data is wider.

## Part B: load procedure (`04_load_bronze.sql`) `bronze.load_bronze @run_id varchar(64), @run_date varchar(10)`
For each active row of `audit.load_config` in `load_order`:
1. Insert a `audit.bronze_load_log` row (status 'started', `run_id` = the parameter).
2. `TRUNCATE TABLE` the target, then `COPY INTO` it from the OneLake file
   `https://onelake.dfs.fabric.microsoft.com/<workspace-id>/<lakehouse-id>/Files/landing/<source_system>/<run_date>/<file_name>`
   with `FILE_TYPE = 'CSV', FIRSTROW = 2`. Use SQL variables or a documented placeholder for the two ids. Do not invent ids.
   Use dynamic SQL for the table name and path. Check the CRLF line ending and the quoted-field facts in the profile
   (`FIELDTERMINATOR`, `ROWTERMINATOR`) against Learn.
3. Update the log row: rows loaded (`@@ROWCOUNT` or a count of the table), status 'succeeded', end time UTC.
   Update `audit.load_config` last_load_utc, last_status, last_row_count.
4. On failure of one file: log status 'failed' with the error message, update config, and RAISE the error at the end
   so the pipeline run fails (Q6: bronze loads stop the run). Use TRY/CATCH only if Learn confirms it in Fabric Warehouse;
   otherwise say so in the file header and use the simplest supported form.
Put the run id parameter first and bound to the pipeline run id (review finding 2026-12-06).

## Part C: checks (`05_check_bronze.sql`) `bronze.check_bronze @run_id varchar(64)`
Count only, never fail the run (Q6, warning severity). Write one `audit.dq_results` row per check, layer 'bronze':
- crm_cust_info: null `cst_id` (expect 4); duplicate `cst_id` rows (expect 11).
- Any other check the profile shows, up to 6 checks in total. Cite the profile field for each.

## Part D: pipeline recipe (`pl_dwh_full_load.README.md`)
Do NOT write pipeline JSON. Write a numbered recipe, under 70 lines, of the activities in order:
Set Variable `run_date` (UTC) > Lookup `LookupLoadConfig` > ForEach > Copy (HTTP to Lakehouse) > Stored procedure `load_bronze`
(pass `@pipeline().RunId` and `@variables('run_date')`) > Stored procedure `check_bronze` > alert placeholder.
For each activity: the exact tab and field names, the expression, and the Learn URL. Mark `[unverified UI]` for any field name you did not confirm.

## Done when
- The four files exist and nothing else changed (`git status --short`).
- Final message: what you built; every Fabric fact you could not confirm on Learn; columns where the data is wider than the course width. Under 150 words.
