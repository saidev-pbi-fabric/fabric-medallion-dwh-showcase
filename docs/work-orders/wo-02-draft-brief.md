# Brief for Codex: draft the Step 3 bronze work order (work order 2)

Folder: the repo root, branch `feature/03-bronze`. Do not commit. Do not switch branch.
Write ONE new file only: `docs/work-orders/wo-02-step3-bronze.md`. Read anything, change nothing else.
Never run bare `python` or `node` or any interactive program. No em dashes. No employer, client or colleague names.

## Read first
- `docs/work-orders/wo-00-codex-status-row.md` (the work-order format to copy)
- `PLAN.md` section 7 (locked decisions Q2, Q3, Q6, work orders, metadata-driven load)
- `docs/execution-plan.md` Step 3/7, `docs/naming_conventions.md`, `docs/requirements.md`
- Course files: `_course/03_scripts/bronze/` (DDL and load proc), `_course/01_datasets/` (the 6 CSVs: list names and headers)
- `docs/profile/profile_facts.json` (column types seen in the data)

## The work order must hold, on about one page
1. Goal of Step 3 in two sentences.
2. Items Fabric needs, in build order: config table (one row per source file: source, entity, file URL, landing path, target table, load type = full, active flag), pipeline with Lookup > ForEach > Copy (GitHub URL to `Files/landing/<source>/<date>/`), 6 bronze table DDLs (course DDL, Fabric Warehouse data types), proc `bronze.load_bronze` using COPY INTO from OneLake, bronze warning checks that only log (Q6), audit log rows.
3. For each item: who does it, in three columns: Codex builds (files in the repo), Claude checks (live Fabric, Learn syntax), Saidev clicks (portal only, first-of-kind steps he wants to learn). Mark every Fabric syntax you are not sure of as `[check on Learn]`. Do not invent syntax.
4. A file list: exact repo paths for each file Codex will write later (sql/, pipeline JSON, config seed CSV).
5. "Done when": row counts per bronze table match the CSV row counts, audit log has one row per file, the data flow diagram exists.
6. Open questions for Saidev, numbered, at most 5.

## Done when
- The file exists and is under 150 lines.
- Your final message lists the open questions and anything you could not find. Under 120 words.
