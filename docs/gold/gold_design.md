# Gold design sheet (Step 5, draft 2026-12-07)

Status: AGREED 2026-12-10 (all 8 items decided). Built and run, see docs/proofs/gold-first-run/. Saidev and Claude agree each open item, one per turn. Codex builds only after his yes.
Real project practice, not course shortcuts: where the course simplifies, this sheet says so and says what a real project does.

## 1. Why gold exists
Silver holds clean copies of the six source tables, still shaped like the source systems (CRM and ERP).
Gold reshapes them for analysis: one table per business thing (customer, product) and one table of events (sales lines).
This shape is a star schema: a fact table in the middle, dimension tables around it.
Report tools and the semantic model (Step 6) read gold only, never silver.

## 2. What the course does, and what we change
| Topic | Course | Ours | Why |
|---|---|---|---|
| Object type | Views | Tables (Q1, 2026-11-30) | Fast reads, fixed snapshot per run, Direct Lake reads tables |
| Load | None (views compute on read) | Procedure gold.load_gold, all or nothing over all gold tables | Same pattern as silver: users never see half a load |
| Checks | Two queries in a test file | Procedure gold.check_gold, stop and warning checks into audit.dq_results | Q6: stop checks on silver and gold |
| Log | None | Append-only gold load log | Same as silver |
| Date table | None | Proposed gold.dim_date (item 3) | Every report and the semantic model need one |

## 3. Tables (proposed)
| Table | Grain (one row per) | Built from | Business key | Surrogate key |
|---|---|---|---|---|
| gold.dim_customers | customer | silver.crm_cust_info + erp_cust_az12 + erp_loc_a101 | customer_id (cst_id) | customer_key |
| gold.dim_products | current product | silver.crm_prd_info + erp_px_cat_g1v2 | product_number (prd_key) | product_key |
| gold.fact_sales | sales order line | silver.crm_sales_details + both dims | order_number + product | none (fact) |
| gold.dim_date (proposed) | calendar day | generated | date | date_key (yyyymmdd) |

Expected counts [live silver 2026-12-07]: customers 18484, sales 60398. Current products: to be counted in the one Fabric read before the build.

## 4. Join rules (course, kept)
- Customers: CRM is the main record. ERP adds birth date and country, joined on cst_key = cid. LEFT JOIN, so no customer is lost.
- Gender: CRM value first. If CRM says n/a, take the ERP value, else n/a.
- Products: only current rows (prd_end_dt IS NULL). Category from ERP on cat_id = id, LEFT JOIN.
- Fact: sales join to dim_products on prd_key and to dim_customers on cst_id.

## 5. Open items for discussion (one per turn)
1. Surrogate keys. Course: ROW_NUMBER on every run, so keys change between runs. Real project: stable keys that never change for a business key. Options: (a) course way, safe only while every run rebuilds fact and dims together; (b) a key map table that keeps each key forever. Proposal: (a) now, write the limit down, (b) in Phase 2 with SCD type 2.
2. Unknown rows. Course: a sales line with no matching product or customer gets a NULL key. Real project: a fixed "unknown" row (key -1) in each dim, so totals never drop rows. Proposal: add unknown rows, and a stop check if any fact row uses one.
3. Date dimension. Not in the course. Proposal: gold.dim_date, one row per day over the sales date range, with year, quarter, month, month name, week day. Fact keeps the three dates.
4. The 7 products with no category (Q1 2026-12-07 "keep and list"). Gold shows them as category "n/a" or leaves NULL. Proposal: "n/a", so reports show a visible group, plus a warning check.
5. Product history. Course drops old product rows. Sales from before a price change still join, because prd_key stays the same. Proposal: keep the course rule now, history in Phase 2.
6. Column names. Course renames to business names (customer_number, first_name). Proposal: keep the course names, lower case with underscores (naming conventions doc).
7. Load method. Proposal: one transaction, truncate and insert all gold tables, same as silver. Fact loads after the dims.
8. Gold checks. Proposed stop checks: unique surrogate keys in each dim, no fact row with a missing or unknown key, fact row count = silver sales row count, sales_amount total = silver total. Warnings: products with category n/a, customers with no country or birth date.

## 6. Files Codex will write (after agreement)
1. sql/05_gold/01_create_gold_tables.sql: gold tables and the gold load log.
2. sql/05_gold/02_load_gold.sql: gold.load_gold @run_id.
3. sql/05_gold/03_check_gold.sql: gold.check_gold @run_id.
4. docs/gold/expected_numbers.md: written by Claude before the first run.

## 7. Decisions (filled in as we agree)
| Item | Decision | Saidev's words | Date |
|---|---|---|---|
| 1 Surrogate keys | Course way (ROW_NUMBER each run) now. Limit written down. Key map table in Phase 2 with SCD2. | "yes" (to the proposal) | 2026-12-10 |
| 2 Unknown rows | Row with key -1 "Unknown" in dim_customers and dim_products. Stop check: fail the load if any fact row uses -1. Cause is then judged: source data, silver transformation, or business rule. | "yes accept the -1 rows with the stop check" | 2026-12-10 |
| 3 Date dimension | gold.dim_date, one row per day over the sales date range. Columns: date, year, quarter, month number, month name, week day. Key yyyymmdd. Fact keeps its three dates. | "yes accept gold.dim_date" | 2026-12-10 |
| 4 Products with no category | Category shown as "n/a" (not NULL). Warning check counts them each run; it does not stop the load. | "yes accept n/a with the warning check" | 2026-12-10 |
| 5 Product history | dim_products keeps current rows only (prd_end_dt IS NULL) in Phase 1. Limit written down: old sales show current product details, not details at sale time. Full history (SCD2) in Phase 2 with the key map table. | "yes accept current-rows-only rule for Phase 1" | 2026-12-10 |
| 6 Column names | Keep the course business names, lower case with underscores. Full name list goes in the Codex brief. | "yes accept the course column names" | 2026-12-10 |
| 7 Load method | One transaction (all or nothing). Truncate and insert every gold table. Dimensions first, fact table after. Limit: full rebuild each run, fine at this size, incremental load later. | "yes accept one transaction, truncate and insert, dimensions first" | 2026-12-10 |
| 8 Gold checks | Stop: unique surrogate keys per dim; no fact row with -1 or empty key; fact rows = silver sales rows; sales_amount total = silver total. Warning: products with category n/a; customers with no country or birth date. | "yes accept these 4 stop checks and 2 warning checks" | 2026-12-10 |

## 8. Where the build differs from this design (checked 2026-12-20)

The agreed decisions above stay as written. A review of the gold SQL found three differences. Saidev chose to correct the note and keep the SQL (2026-12-20, "Fix the note"). They are known limits.

1. Date keys. Section 7 item 8 says unique keys are checked in each dimension. The gold check covers customer and product keys and product numbers. It does not check date keys. The date key is the date written as yyyymmdd, so it is unique by construction.
2. Unknown keys. Section 7 item 2 says a fact row with key -1 fails the load. In the build, the load commits first. The separate gold check then fails the run if it finds a -1 key. Silver works the same way, and an earlier review kept this on purpose.
3. Date range. Section 5 item 3 says one row per day over the sales date range. The core loader takes the earliest and latest of the order, shipping and due dates. The later semantic extension rebuilds whole years, so the table can be wider than the sales dates.

Source of the line ranges: `docs/portfolio/dictionary-sources.md`.
