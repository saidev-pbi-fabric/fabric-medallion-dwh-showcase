# Work order 05: gold SQL build brief (Codex)

Built from `docs/templates/codex-brief-template.md`. Date: 2026-12-10.

## 1. Goal, branch, and allowed files

Write the gold table script, the gold load procedure, and the gold check procedure on branch `feature/05-gold`.
Write files only. Touch only the three paths in section 5. Do not commit. Do not run anything in Fabric.

## 2. Real project practice

`Real project practice, not course shortcuts: where the course simplifies, the brief must say so and say what a real project does instead.`

- The course builds gold as views that compute on every read. Build physical tables, loaded by one procedure in one transaction, so a failed load leaves the last good data in place.
- The course has no unknown members. Add a key -1 row to each dimension so no sale is dropped.
- The course has no date table. Add `gold.dim_date`.
- The course has no checks and no load log for gold. Add both, in the silver style.
- The course makes surrogate keys with ROW_NUMBER on every read. We keep ROW_NUMBER on every load (decision 1) and write the limit in the header: keys can change between loads, which is safe only because dimensions and fact reload together.

## 3. Design summary

Agreed design sheet: `docs/gold/gold_design.md` (section 7 holds the 8 decisions).

| Date | Question | Decision | Owner |
| --- | --- | --- | --- |
| 2026-11-30 | How is gold stored? | Physical tables. "Tables for gold" (PLAN.md section 7). | Saidev |
| 2026-12-10 | 1 Surrogate keys | Course way (ROW_NUMBER each load) now. Key map table in Phase 2. "yes" | Saidev |
| 2026-12-10 | 2 Unknown rows | Key -1 "Unknown" row in dim_customers and dim_products. Stop check on fact rows using -1. "yes accept the -1 rows with the stop check" | Saidev |
| 2026-12-10 | 3 Date table | `gold.dim_date`, one row per day, key yyyymmdd. "yes accept gold.dim_date" | Saidev |
| 2026-12-10 | 4 No category | Category "n/a" plus a warning check. "yes accept n/a with the warning check" | Saidev |
| 2026-12-10 | 5 Product history | Current rows only (`prd_end_dt IS NULL`). "yes accept current-rows-only rule for Phase 1" | Saidev |
| 2026-12-10 | 6 Column names | Course names, lower case with underscores. "yes accept the course column names" | Saidev |
| 2026-12-10 | 7 Load method | One transaction, truncate and insert, dimensions before fact. "yes accept one transaction, truncate and insert, dimensions first" | Saidev |
| 2026-12-10 | 8 Checks | 4 stop and 2 warning checks. "yes accept these 4 stop checks and 2 warning checks" | Saidev |

### Table definitions (binding)

Use the column names and the join rules from `_course/03_scripts/gold/ddl_gold.sql`. Types follow the silver tables.

- `gold.dim_customers`: customer_key int NOT NULL, customer_id int, customer_number varchar(50), first_name, last_name, country, marital_status, gender (all varchar(50)), birthdate date, create_date date.
  - Key: ROW_NUMBER() OVER (ORDER BY cst_id). Joins as in the course (CRM main, ERP birthdate and gender fallback, location country).
  - Unknown row: customer_key -1, customer_id -1, customer_number 'n/a', first_name 'Unknown', last_name 'Unknown', country 'n/a', marital_status 'n/a', gender 'n/a', birthdate NULL, create_date NULL.
- `gold.dim_products`: product_key int NOT NULL, product_id int, product_number varchar(50), product_name, category_id, category, subcategory, maintenance (varchar(50)), cost int, product_line varchar(50), start_date date.
  - Key: ROW_NUMBER() OVER (ORDER BY prd_start_dt, prd_key). Only rows with `prd_end_dt IS NULL`. Category fields COALESCE to 'n/a' when no ERP match (decision 4).
  - Unknown row: product_key -1, product_id -1, product_number 'n/a', product_name 'Unknown', category_id 'n/a', category 'n/a', subcategory 'n/a', maintenance 'n/a', cost NULL, product_line 'n/a', start_date NULL.
- `gold.fact_sales`: order_number varchar(50), product_key int NOT NULL, customer_key int NOT NULL, order_date date, shipping_date date, due_date date, sales_amount int, quantity int, price int.
  - Unmatched product or customer gets key -1 (COALESCE after the LEFT JOIN). No NULL keys.
- `gold.dim_date`: date_key int (yyyymmdd), full_date date, year int, quarter int, month_number int, month_name varchar(20), week_day_number int (Monday = 1, computed so it does not depend on DATEFIRST), week_day_name varchar(20).
  - One row per day from the earliest to the latest date across order, ship and due dates in silver sales. Generate rows without a recursive CTE and without cursors (for example ROW_NUMBER over silver.crm_sales_details, then DATEADD). Fail with a clear error if the range needs more rows than the source has.
- Gold load log: `audit.gold_load_log`, same shape and rules as `audit.silver_load_log`. Append-only.

## 4. Read first

1. `docs/gold/gold_design.md`
2. `PLAN.md` section 7 and `CLAUDE.md`
3. `_course/03_scripts/gold/ddl_gold.sql` and `_course/04_tests/quality_checks_gold.sql`
4. `sql/04_silver/01_create_silver_tables.sql`, `sql/04_silver/02_load_silver.sql`, `sql/04_silver/03_check_silver.sql`
5. `sql/03_bronze/02_create_audit_tables.sql` and `docs/naming_conventions.md`

## 5. Files to write

Each file starts with a header comment: what it does, what it needs, how to run it, what it produces.

1. `sql/05_gold/01_create_gold_tables.sql`: creates the four gold tables and `audit.gold_load_log`. Safe to rerun. No column defaults (Warehouse does not support them).
2. `sql/05_gold/02_load_gold.sql`: `CREATE OR ALTER PROCEDURE gold.load_gold`. Same run and attempt pattern as `silver.load_silver`. Needs a passed silver check. Load order: dim_customers, dim_products, dim_date, fact_sales.
3. `sql/05_gold/03_check_gold.sql`: `CREATE OR ALTER PROCEDURE gold.check_gold @run_id`. Writes to `audit.dq_results`. Stop checks:
   1. customer_key unique in dim_customers and product_key unique in dim_products.
   2. No fact_sales row has product_key or customer_key equal to -1 or NULL.
   3. fact_sales row count equals silver.crm_sales_details row count.
   4. SUM(sales_amount) in fact_sales equals SUM(sls_sales) in silver (use bigint).
   Warning checks:
   1. Count of products with category 'n/a' (excluding the -1 row).
   2. Count of customers with country 'n/a' or NULL, or birthdate NULL (excluding the -1 row).
   The procedure throws when a stop check fails, as silver does.

## 6. Design rules

Load all gold tables in one transaction. Roll back the whole load on any error, then append a failure row to the log. Keep earlier log rows. Define each shared rule once (for example, the unknown-member values). Add only what this brief asks for. Use plain Warehouse T-SQL with no cursors. If unsure about syntax support, use the plain form and say so in the handoff.

## 7. Acceptance list

Mark each item Pass or Fail in the same review and cite file and line.

1. All three scripts exist and each header covers what, needs, how to run, and output.
2. The table script creates `gold.dim_customers`, `gold.dim_products`, `gold.dim_date`, `gold.fact_sales`, and `audit.gold_load_log` with the columns in section 3.
3. One transaction covers every gold table write. The error path rolls back.
4. The load appends log rows, keeps earlier attempts, and logs failure after rollback.
5. The -1 unknown rows are inserted into both dimensions and the fact uses COALESCE to -1. No NULL keys.
6. dim_products keeps only `prd_end_dt IS NULL` rows and shows 'n/a' for missing category fields.
7. dim_date covers the min to max of all three sales dates and has a unique date_key.
8. check_gold has the 4 stop checks and 2 warning checks, writes to `audit.dq_results`, and throws on a stop failure.
9. No cursors. No feature outside the agreed design. The header states the surrogate key limit (decision 1).
10. No em dashes, no employer names.

## 8. Expected numbers

Claude writes `docs/gold/expected_numbers.md` before the first run. Live silver reads, 2026-12-10: customers 18484, products all 397, current products 295, current products with no category 7, sales 60398, sales without a customer 0, sales without a current product 0, sales amount total 29356250, date range 20101229 to 20140209.

## 9. Failure drill

Done later by Claude on a Warehouse copy, never on real data. Load a baseline, force an error after the first gold table write, then check that all gold tables match the baseline, the failure was logged, and earlier log rows are still present.

## 10. Handoff

At most 8 lines: files written, doubts, acceptance items not met, where the course practice differs.

## 11. Fixed safety lines

Never run bare python or node or an interactive program.  
Never kill a process you did not start.  
No em dashes.  
No employer names.
