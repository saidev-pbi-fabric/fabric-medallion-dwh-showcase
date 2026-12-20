# Gold expected numbers (written before the first gold run)

Date written: 2026-12-10. Source: live read-only queries on the silver tables in `wh_dwh_medallion` [live, 2026-12-10]. Gold has not run yet.

## Row counts after the first load

| Table | Expected rows | How derived |
|---|---|---|
| gold.dim_customers | 18485 | 18484 silver customers + 1 unknown row (-1). No duplicate cst_id or cst_key in silver (0 found). |
| gold.dim_products | 296 | 295 current products (`prd_end_dt IS NULL`, 397 in all) + 1 unknown row. No duplicate current prd_key (0 found). |
| gold.dim_date | 1139 | One row per day, 2010-12-29 to 2014-02-09 inclusive (DATEDIFF + 1 = 1139). Range is the min and max across order, ship and due dates. |
| gold.fact_sales | 60398 | Equal to silver.crm_sales_details. LEFT JOINs add no rows because keys are unique. |

## Check results

| Check | Type | Expected |
|---|---|---|
| Unique customer_key and product_key | stop | pass (0 duplicates) |
| No fact row with key -1 or NULL | stop | pass (0 sales without a customer, 0 without a current product) |
| Fact rows = silver sales rows | stop | pass (60398 = 60398) |
| Fact sales_amount total = silver total | stop | pass (29356250 = 29356250) |
| Products with category n/a (excluding -1 row) | warning | 7 |
| Customers with country n/a or NULL, or birthdate NULL (excluding -1 row) | warning | 353 (337 country n/a or NULL, 16 birthdate NULL, no overlap) |

## Other facts for the run

- 19 silver sales lines have a NULL order date. Gold keeps them with a NULL order_date. They are not an error.
- Gold objects before the run: none expected. The first read of the gold schema through the SQL endpoint failed ("not supported in distributed processing mode"), so absence is [unverified]. Check in the script 01 run.
- Any number that differs from this table after the run is a finding. Explain it before changing this file.
