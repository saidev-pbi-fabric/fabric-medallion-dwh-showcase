# Execution plan: course chapters to Fabric steps

Written 2026-12-02 from the course repo (commit aabd492, cloned to `_course/`, git-ignored) and PLAN.md section 7.
Rule: the course decides the logic. We change only what Fabric needs, and we add only what the course leaves out.
Status marks: [x] done, [ ] to do, [?] open question for Saidev.

## Phase 1 steps (7 steps: Step 6 "semantic model" was removed on 2026-11-30)

### Step 1/7: Setup (course chapters 5, 6, 12 to 16) [x]
- [x] Fabric folder, landing Lakehouse, one Warehouse, schemas bronze, silver, gold, audit.
- [x] GitHub repo, branches main, dev, feature/<step>.
- [x] Notion project page.
- Fabric change: no CREATE DATABASE. The Warehouse is the database, schemas are made with T-SQL.

### Step 2/7: Requirements and architecture (chapters 7 to 11, 13, 18, 24)
- [x] Profile the 6 source files (our extra; the course does this by hand in chapters 18 and 24). Report: docs/profile/profile_report.html.
- [ ] Requirements: copy the course requirements (`02_docs/requirements.md`) into docs/requirements.md, plus a Fabric column (what changes in Fabric).
- [ ] Naming conventions: adopt the course file as is (snake_case, `<source>_<entity>` in bronze and silver, `dim_`/`fact_` in gold, `dwh_` technical columns, `load_<layer>` procs).
- [x] Architecture diagram (Archify, 2026-12-02): docs/diagrams/architecture.archify.json, .html, .svg, .png.
- [ ] Map each profile finding to the course rule (table below). No new business decisions.
- [x] Close: push feature/02-requirements, PR into dev (PR 2 merged 2026-12-06), quiz.

### Step 3/7: Bronze (chapters 17 to 22)
- [x] Pipeline Copy activity: 6 CSVs from the course GitHub URL to Lakehouse Files/landing/<source>/<date>/.
- [x] DDL for 6 bronze tables (course `ddl_bronze.sql`, Fabric data types).
- [x] Proc `bronze.load_bronze`: course uses BULK INSERT from local disk. Fabric: COPY INTO from OneLake (check the live syntax first).
- [x] Data flow diagram for bronze (Archify, 2026-12-06): docs/diagrams/bronze-data-flow.archify.json, .html, .svg (PNG export failed; the docs page uses the SVG).

### Step 4/7: Silver (chapters 23 to 33)
- [x] DDL for 6 silver tables plus `dwh_create_date` (2026-12-07; also sales_rejects, sales_stage, audit.silver_load_log: nine tables).
- [x] Proc `silver.load_silver`: course logic table by table, all or nothing in one transaction (2026-12-07, proof: docs/proofs/silver-first-run/).
- [x] Silver checks: 37 stop checks and 8 warning checks written to audit.dq_results (2026-12-07; 0 of 37 failing on the first run).

### Step 5/7: Gold (chapters 34 to 44)
- [ ] dim_customers, dim_products, fact_sales. Course builds views; we build tables (decision Q1, 2026-11-30).
- [ ] Gold checks: course `quality_checks_gold.sql`.
- [ ] Data catalog and star schema diagram.

### Step 6/7: Orchestration (our extra)
- [ ] One pipeline: copy > bronze (warning checks, log only) > silver > silver critical checks > gold > gold critical checks > pass/fail alert. Any failed step (copy, a load, or a critical check) stops the run and sends the fail alert. The pass alert goes out only after the gold checks pass. Schedule it.

### Step 7/7: Tests and evidence (our extra)
- [ ] Row counts per layer, check results, run history, screenshots.

## Profile findings mapped to the course silver rules

| Profile finding | Course rule (proc_load_silver / gold) |
|---|---|
| Customer ID not unique (11 rows) | ROW_NUMBER by cst_id, newest cst_create_date wins |
| Customer ID null (4 rows) | WHERE cst_id IS NOT NULL (rows dropped) |
| Order date invalid (19 rows) | 0 or length not 8 becomes NULL (all 3 date columns). Fabric safety change: use TRY_CONVERT(date, ..., 112) so an 8-digit non-date such as 20240230 also becomes NULL instead of failing the load (same result on today's data: 0 such values) |
| Sales missing or wrong (35 rows) | sales = quantity x ABS(price) when sales is null, 0 or below, or wrong; price = sales / NULLIF(quantity, 0) when price is null or 0 or below (NULLIF stops a divide by zero) |
| Product end date before start (200 rows) | end date = next version's start date minus 1 day |
| Birth dates out of range (31 rows) | future dates become NULL; dates before 1924 stay |
| Inconsistent codes | gender, marital status, product line, country mapped to full words, else 'n/a' |
| Keys need a fix (3 pairs) | remove 'NAS' prefix, remove '-', split prd_key into cat_id and prd_key |
| Leading and trailing spaces | TRIM on names and codes |
| Missing gender in CRM (4,578 rows) | gold: CRM gender unless 'n/a', then ERP gender |
| Products with no category (7 rows) | gold LEFT JOIN keeps them with empty category |
| Product cost null (2 rows) | ISNULL(prd_cost, 0) |

## Open questions for Saidev
- [x] Q6 (2026-12-02, Saidev: "yes, agree"): stopping checks run on silver and gold only. Bronze checks count the same problems and log them as warnings. Reason: bronze is a raw copy and always holds 4 null and 11 duplicate customer IDs, which the course cleans in silver.
