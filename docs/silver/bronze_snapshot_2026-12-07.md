# Bronze snapshot for the silver build (read once, 2026-12-07)

What: results of one read-only T-SQL query against wh_dwh_medallion (bronze schema), run through the SQL endpoint.
Use: input for the silver problem list and for silver.load_silver. Read it instead of querying Fabric again.
Status: [live 2026-12-07] counts and probes. Row counts match the profile report (cust 18494, prd 397, sales 60398).

| Probe | Result |
|---|---|
| rows crm_cust_info | 18494 |
| rows crm_prd_info | 397 |
| rows crm_sales_details | 60398 |
| rows erp_loc_a101 | 18484 |
| rows erp_cust_az12 | 18484 |
| rows erp_px_cat_g1v2 | 37 |
| cust: null cst_id | 4 |
| cust: duplicate cst_id keys | 5 |
| cust: cst_gndr values | F=6848, NULL=4578, M=7068 |
| cust: cst_marital_status values | S=8474, NULL=7, M=10013 |
| cust: names with leading or trailing spaces | 26 |
| prd: null prd_cost | 2 |
| prd: end date before start date | 200 |
| prd: prd_line values | `S `=54, NULL=17, `M `=112, `R `=162, `T `=52 (values carry a trailing space) |
| prd: prd_key examples | CO-RF-FR-R92B-58, CO-RF-FR-R92R-58, AC-HE-HL-U509-R |
| prd: distinct keys vs rows | 295 keys / 397 rows (history rows per product) |
| sales: bad order date (null, 0 or not 8 digits) | 19 |
| sales: order date after ship or due date | 0 |
| sales: sales not equal quantity x price, or null or zero or negative | 23 |
| sales: null, zero or negative price | 12 |
| sales: customer id missing from cust_info | 0 |
| erp_cust: cid starting with NAS | 11042 |
| erp_cust: birth date in the future | 16 |
| erp_cust: birth date before 1924-01-01 | 15 |
| erp_cust: gen values | Female=8391, `F `=5, NULL=1472, M with space=4, Male=8608, blank (3 spaces)=4 |
| erp_loc: cid containing a dash | 18484 |
| erp_loc: cntry values | United States=3391, NULL=332, France=1810, US=1500, Germany=1214, Canada=1571, Australia=3591, United Kingdom=1913, USA=2591, blank=5, DE=566 |
| erp_px: maintenance values | Yes=20, No=17 |
| prd: category ids (first 5 characters, dash to underscore) not found in erp_px | 7 |

Note on gen values: the exact spacing of the "F " and "M " values is as the query printed them. Silver must trim before it maps.
