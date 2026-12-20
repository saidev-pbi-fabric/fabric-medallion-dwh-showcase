# Brief for Codex: Step 3 build part 1 (Learn checks, config table, log tables)

Folder: the repo root, branch `feature/03-bronze`. Do not commit. Do not switch branch.
Write ONLY these files:
- `docs/work-orders/wo-02-learn-checks.md`
- `sql/03_bronze/01_create_load_config.sql`
- `sql/03_bronze/load_config_seed.csv`
- `sql/03_bronze/02_create_audit_tables.sql`
Never run bare `python` or `node` or any interactive program. Never create temp folders inside the repo.
No em dashes. No employer, client or colleague names. Every SQL file starts with a header comment:
what it does, prerequisites, how to run, expected output.

Read first: `docs/work-orders/wo-02-step3-bronze.md` (approved plan, decisions in "Open questions"),
`docs/naming_conventions.md`, `docs/execution-plan.md`, `_course/03_scripts/bronze/`.

## Part A: Learn checks (use the microsoft-learn MCP tools; quote nothing you did not read)
Write `wo-02-learn-checks.md`, under 60 lines, each fact with its Learn URL:
1. Fabric Warehouse data types: which types to use for the bronze columns (text, int, date, decimal).
   Note any type the course DDL uses that Fabric Warehouse does not support (for example nvarchar, datetime).
2. Constraints in Fabric Warehouse: are PRIMARY KEY, IDENTITY, DEFAULT supported, and how.
3. Pipeline layout: Lookup activity reading a Warehouse table, ForEach over `@activity('...').output.value`,
   Copy activity with an HTTP source and a Lakehouse Files sink, and how to pass item fields
   (`@item().<column>`) and a UTC run date (`@formatDateTime(utcNow(), 'yyyy-MM-dd')`) into the Copy paths.
4. Script or Stored procedure activity: how a pipeline calls a Warehouse stored procedure with parameters.

## Part B: config table `audit.load_config`
One row per source file. Columns, with a short comment on each column in the DDL saying why it exists:
`config_id` (int), `source_system` (crm or erp), `entity` (for example cust_info), `file_name`,
`source_url` (raw GitHub URL pinned to course commit aabd492), `landing_folder` (Files/landing/<source_system>),
`target_schema`, `target_table`, `load_type` (only 'full' in Phase 1), `is_active` (bit),
`load_order` (int), `last_load_utc` (datetime2(6), null until first run), `last_status` (varchar),
`last_row_count` (int). Use only types and constraints that Part A confirms.
Seed file: 6 rows, matching the plan's Facts table exactly. Also add the INSERT statements to the DDL file.
Get the exact raw URL form by reading `_course` git remote and file paths; do not guess the repo owner.

## Part C: log tables
- `audit.bronze_load_log`: run_id (pipeline run id, varchar), config_id, target_table, load_start_utc,
  load_end_utc, rows_loaded, status, error_message.
- `audit.dq_results`: run_id, layer, check_name, target_table, issue_count, severity ('warning' for bronze),
  checked_utc.

## Done when
- The four files exist, no other file changed (`git status --short`).
- Final message: what you built, every Fabric fact you could not confirm on Learn. Under 150 words.
