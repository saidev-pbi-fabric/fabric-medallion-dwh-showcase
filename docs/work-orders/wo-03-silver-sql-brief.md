# Work order 3: silver SQL (brief for Codex, 2026-12-07)

Goal: write the T-SQL for the silver layer of wh_dwh_medallion. Write files only. You cannot run SQL (no Fabric access). Branch: feature/04-silver. Do not commit. Do not touch files outside sql/04_silver/.

Read first (all in this repo):
1. docs/silver/silver_problems.md  (the agreed problem list; the Decisions table at the end is binding)
2. docs/silver/bronze_snapshot_2026-12-07.md  (live counts)
3. _course/03_scripts/silver/ (the course DDL and proc_load_silver.sql) and _course/04_tests/quality_checks_silver.sql
4. sql/03_bronze/*.sql  (our patterns: header comment, CREATE OR ALTER PROCEDURE, run_id, audit logging, transaction and rollback, audit.dq_results)
5. docs/naming_conventions.md and docs/requirements.md and PLAN.md section 7 (Q6: silver checks stop the pipeline)

Write these three files, numbered by run order, each with a header comment (what it does, prerequisites, how to run, expected output):
- sql/04_silver/01_create_silver_tables.sql  : six silver tables (same names as bronze, schema silver, add dwh_create_date datetime2 default as in the course), plus silver.sales_rejects (rows set aside, with a reject_reason column and the run_id). Idempotent (IF OBJECT_ID ... IS NULL), as bronze.
- sql/04_silver/02_load_silver.sql  : CREATE OR ALTER PROCEDURE silver.load_silver @run_id varchar(64). Truncate and load each table, in the order given at the end of docs/silver/silver_problems.md. Apply every COURSE rule and the decisions: Q1 keep the 7 products with no category; Q2 sales rows still invalid after the course repairs go to silver.sales_rejects and are NOT loaded into silver.crm_sales_details, the load goes on; Q3 keep birth dates before 1924-01-01, future birth dates become NULL. Log one audit row per table (follow the bronze log pattern; check audit table columns in sql/03_bronze/02_create_audit_tables.sql, add a table only if needed, in a numbered file). One transaction per table, rollback and logged error on failure.
- sql/04_silver/03_check_silver.sql  : CREATE OR ALTER PROCEDURE silver.check_silver @run_id varchar(64). Write results to audit.dq_results with layer = 'silver'. STOP checks (severity error, the procedure THROWs after writing all rows): the course tests that must be zero (null or duplicate keys, untrimmed text, bad status or gender or product line values, dates out of order, sales total not equal quantity x price, future birth dates, ERP keys not matching CRM keys). WARNING checks (never throw): the 7 products with no category row, the 15 birth dates before 1924, the count of rows in silver.sales_rejects.

Warehouse limits: Fabric Warehouse T-SQL. No temp-table tricks that Fabric Warehouse does not support; use CTEs, CTAS or INSERT ... SELECT. No cursors. If you are unsure a feature works in Fabric Warehouse, use the plainer form and say so in the handoff.

Done when: three files exist, every COURSE and OURS row of silver_problems.md is covered by a rule or a check, and each file has the header comment.
Handoff: your last message is at most 8 lines: files written, anything you were unsure about, rows of the problem list you did not cover.
Never run bare python or node or an interactive program. Never kill a process you did not start. No em dashes. No employer names.
