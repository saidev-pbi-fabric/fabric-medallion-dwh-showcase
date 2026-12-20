# Data Dictionary: sm_dwh_sales

The first sections describe the semantic model. The gold table contract below records warehouse types and source rules. The Buyer Rank axis is a standalone calculated table.

## Sales

**Role:** Fact &nbsp;·&nbsp; **Grain:** one row per sales order line (60,398 rows) &nbsp;·&nbsp; **Storage:** Direct Lake

One row per sales order line (gold.fact_sales). 60,398 lines. All measures live here.

| Column | Type | Hidden? | Source column | Sort by | Description |
|---|---|---|---|---|---|
| Order Number | string | No | order_number | - | Sales order number, for example SO43924. One order holds one or more sales lines. Use it to list orders, not to count them: the Orders measure counts orders. |
| product_key | int64 | Yes | product_key | - | (none: hidden technical column) |
| customer_key | int64 | Yes | customer_key | - | (none: hidden technical column) |
| order_date | dateTime | Yes | order_date | - | (none: hidden technical column) |
| shipping_date | dateTime | Yes | shipping_date | - | (none: hidden technical column) |
| due_date | dateTime | Yes | due_date | - | (none: hidden technical column) |
| sales_amount | int64 | Yes | sales_amount | - | (none: hidden technical column) |
| quantity | int64 | Yes | quantity | - | (none: hidden technical column) |
| price | int64 | Yes | price | - | (none: hidden technical column) |

## Customer

**Role:** Dimension &nbsp;·&nbsp; **Grain:** one row per customer, plus the Unknown row (key -1) &nbsp;·&nbsp; **Storage:** Direct Lake

One row per customer (gold.dim_customers). Key -1 is the Unknown row; the gold check fails if a sales line uses it.

| Column | Type | Hidden? | Source column | Sort by | Description |
|---|---|---|---|---|---|
| customer_key | int64 | Yes | customer_key | - | (none: hidden technical column) |
| Customer ID | int64 | Yes | customer_id | - | (none: hidden technical column) |
| Customer Number | string | No | customer_number | - | Customer business number from CRM, for example AW00011000. Use to identify one customer. |
| First Name | string | No | first_name | - | Customer first name from CRM. |
| Last Name | string | No | last_name | - | Customer last name from CRM. |
| Country | string | No | country | - | Country from ERP. A missing match can also produce NULL. |
| Marital Status | string | No | marital_status | - | Married or Single, from CRM. |
| Gender | string | No | gender | - | Female, Male or n/a. CRM value first, ERP value when CRM has none. |
| Birth Date | dateTime | No | birthdate | - | Customer birth date from ERP. Use the Age Band table and measures for age at the order date. |
| Create Date | dateTime | Yes | create_date | - | CRM create date. Falls after all sales, so it is not used for new-buyer analysis. |

## Product

**Role:** Dimension &nbsp;·&nbsp; **Grain:** one row per current product, plus the Unknown row (key -1) &nbsp;·&nbsp; **Storage:** Direct Lake

One row per current product (gold.dim_products). Key -1 is the Unknown row; the gold check fails if a sales line uses it.

| Column | Type | Hidden? | Source column | Sort by | Description |
|---|---|---|---|---|---|
| product_key | int64 | Yes | product_key | - | (none: hidden technical column) |
| Product ID | int64 | Yes | product_id | - | (none: hidden technical column) |
| Product Number | string | No | product_number | - | Product business number, for example BK-M68B-42. |
| Product Name | string | No | product_name | - | Product name including model, colour and size, for example Mountain-200 Black- 46. |
| Category ID | string | Yes | category_id | - | (none: hidden technical column) |
| Category | string | No | category | - | Bikes, Accessories or Clothing. n/a for 7 products with no category (none sold). |
| Subcategory | string | No | subcategory | - | Product subcategory, for example Road Bikes, Helmets or Jerseys. |
| Maintenance | string | Yes | maintenance | - | (none: hidden technical column) |
| Cost | int64 | Yes | cost | - | Cost on the current product row only. Not used: margin is out of scope (business_problem.md section 7). |
| Product Line | string | No | product_line | - | Road, Mountain, Touring or Other Sales. Accessories and clothing can sit in any line. |
| Start Date | dateTime | Yes | start_date | - | (none: hidden technical column) |

## Date

**Role:** Dimension (marked date table) &nbsp;·&nbsp; **Grain:** one row per calendar day, 2010-01-01 to 2014-12-31 &nbsp;·&nbsp; **Storage:** Direct Lake

One row per day, 2010-01-01 to 2014-12-31 (gold.dim_date). Calendar year, no fiscal year. Marked date table, joined to Sales on order date.

| Column | Type | Hidden? | Source column | Sort by | Description |
|---|---|---|---|---|---|
| date_key | int64 | Yes | date_key | - | (none: hidden technical column) |
| Date | dateTime | No | full_date | - | Calendar day. Sales join here on the order date. Use this table for every time question. |
| Year | int64 | No | year | - | Calendar year of the order date. Sales cover all of 2011 through 2013 and parts of 2010 and 2014. |
| Quarter | int64 | No | quarter | - | Calendar quarter number, 1 to 4. |
| Month Number | int64 | Yes | month_number | - | (none: hidden technical column) |
| Month Name | string | No | month_name | Month Number | Month name, sorted by month number. |
| Month Start | dateTime | No | month_start | - | First day of the month. Sort ascending for a chronological axis across years. |
| Week Day Number | int64 | Yes | week_day_number | - | (none: hidden technical column) |
| Week Day | string | No | week_day_name | Week Day Number | Day of the week name, sorted by the week day number from gold.dim_date. |

## Age Band

**Role:** Lookup (no relationship) &nbsp;·&nbsp; **Grain:** one row per age band (6 rows) &nbsp;·&nbsp; **Storage:** Direct Lake

Static list of age bands (gold.ref_age_band). Not related to Sales: use the Age Band Sales and Age Band Buyers measures with it.

| Column | Type | Hidden? | Source column | Sort by | Description |
|---|---|---|---|---|---|
| Age Band | string | No | age_band | Age Band Order | Customer age band at the order date: Under 35, 35 to 44, 45 to 54, 55 to 64, 65 and over, Unknown. |
| Age Band Order | int64 | Yes | age_band_order | - | (none: hidden technical column) |
| Min Age | int64 | Yes | min_age | - | (none: hidden technical column) |
| Max Age | int64 | Yes | max_age | - | (none: hidden technical column) |

## Basket Type

**Role:** Lookup (no relationship) &nbsp;·&nbsp; **Grain:** one row per basket type (3 rows) &nbsp;·&nbsp; **Storage:** Direct Lake

Static list of basket types (gold.ref_basket_type). Not related to Sales: use the Basket measures with it.

| Column | Type | Hidden? | Source column | Sort by | Description |
|---|---|---|---|---|---|
| Basket Type | string | No | basket_type | Basket Type Order | What an order holds: Bike only, Bike + add-on, or Add-on only (accessories or clothing only). |
| Basket Type Order | int64 | Yes | basket_type_order | - | (none: hidden technical column) |
| Has Bike | boolean | Yes | has_bike | - | (none: hidden technical column) |
| Has Add-on | boolean | Yes | has_addon | - | (none: hidden technical column) |

## Buyer Rank

**Role:** Chart axis (no relationship) &nbsp;·&nbsp; **Grain:** one row per whole percentage from 0 to 100 &nbsp;·&nbsp; **Storage:** Import

Disconnected axis for cumulative sales share by buyer rank. The values are whole percentages from 0 to 100.

| Column | Type | Hidden? | Source column | Sort by | Description |
|---|---|---|---|---|---|
| Buyer Rank Percent | int64 | No | [Value] | - | Percentage of ranked buyers to include in the cumulative sales share. Use as a continuous line chart axis. |

## Notes on this dictionary

- Hidden columns are keys, sort helpers, band limits and fields kept out of use on purpose (Cost, Create Date). Hidden columns are guidance only, not security.
- The Source column in the model tables shows the gold column name or, for Buyer Rank, the calculated source column.
- Gaps and open points are in [open-questions.md](./open-questions.md).

## Gold table contract

Types and nullability below are warehouse definitions, not semantic model types. Hidden means hidden in the semantic model, not secured. Keys are logical: the SQL declares no primary or foreign key constraints. The gold load rebuilds the four core tables together; customer and product keys can change on each load. The two reference tables are static and are not rebuilt by that load. See the [source record](../../portfolio/dictionary-sources.md) for SQL ranges and conflicts.

### gold.dim_customers

**Purpose:** Customer attributes for sales analysis. **Grain:** one row per CRM customer, plus one unknown row. **Primary key:** `customer_key` (logical). **Foreign keys:** none declared.

| Gold column | SQL type | Hidden | Meaning and source or rule |
|---|---|---|---|
| customer_key | int NOT NULL | Yes | Surrogate key; row number ordered by `silver.crm_cust_info.cst_id`; unknown row uses -1. |
| customer_id | int NULL | Yes | CRM customer key, from `silver.crm_cust_info.cst_id`; -1 for unknown. |
| customer_number | varchar(50) NULL | No | CRM customer number, from `silver.crm_cust_info.cst_key`; n/a for unknown. |
| first_name | varchar(50) NULL | No | First name, from `silver.crm_cust_info.cst_firstname`; Unknown for unknown row. |
| last_name | varchar(50) NULL | No | Last name, from `silver.crm_cust_info.cst_lastname`; Unknown for unknown row. |
| country | varchar(50) NULL | No | Country from `silver.erp_loc_a101.cntry`, joined on customer number; n/a for unknown row, NULL if no match. |
| marital_status | varchar(50) NULL | No | Marital status from `silver.crm_cust_info.cst_marital_status`; n/a for unknown. |
| gender | varchar(50) NULL | No | `silver.crm_cust_info.cst_gndr` unless NULL or n/a; otherwise `silver.erp_cust_az12.gen`, then n/a. |
| birthdate | date NULL | No | Birth date from `silver.erp_cust_az12.bdate`, joined on customer number; NULL for unknown. |
| create_date | date NULL | Yes | CRM record creation date from `silver.crm_cust_info.cst_create_date`; NULL for unknown. |

### gold.dim_products

**Purpose:** Current product attributes for sales analysis. **Grain:** one row per current CRM product, plus one unknown row. **Primary key:** `product_key` (logical). **Foreign keys:** none declared. Historical sales use current product details.

| Gold column | SQL type | Hidden | Meaning and source or rule |
|---|---|---|---|
| product_key | int NOT NULL | Yes | Surrogate key; row number ordered by `silver.crm_prd_info.prd_start_dt` and `prd_key`; -1 for unknown. |
| product_id | int NULL | Yes | Product record key from `silver.crm_prd_info.prd_id`; -1 for unknown. |
| product_number | varchar(50) NULL | No | Product number from `silver.crm_prd_info.prd_key`; n/a for unknown. |
| product_name | varchar(50) NULL | No | Product name from `silver.crm_prd_info.prd_nm`; Unknown for unknown. |
| category_id | varchar(50) NULL | Yes | `silver.erp_px_cat_g1v2.id` joined on `silver.crm_prd_info.cat_id`; n/a if missing or unknown. |
| category | varchar(50) NULL | No | `silver.erp_px_cat_g1v2.cat`; n/a if missing or unknown. |
| subcategory | varchar(50) NULL | No | `silver.erp_px_cat_g1v2.subcat`; n/a if missing or unknown. |
| maintenance | varchar(50) NULL | Yes | `silver.erp_px_cat_g1v2.maintenance`; n/a if missing or unknown. |
| cost | int NULL | Yes | Current product cost from `silver.crm_prd_info.prd_cost`; NULL for unknown. |
| product_line | varchar(50) NULL | No | Product line from `silver.crm_prd_info.prd_line`; n/a for unknown. |
| start_date | date NULL | Yes | Product record start date from `silver.crm_prd_info.prd_start_dt`; NULL for unknown. Only rows with `prd_end_dt` NULL are loaded. |

### gold.fact_sales

**Purpose:** Sales amounts and quantities for analysis. **Grain:** one row per silver sales line, subject to dimension joins. **Primary key:** none declared or established; order number and product are the design's business grain, not an enforced unique key. **Foreign keys:** logical `customer_key` to `gold.dim_customers.customer_key` and `product_key` to `gold.dim_products.product_key`; the model relates `order_date` to `gold.dim_date.full_date`. SQL declares no foreign keys.

| Gold column | SQL type | Hidden | Meaning and source or rule |
|---|---|---|---|
| order_number | varchar(50) NULL | No | Order number from `silver.crm_sales_details.sls_ord_num`. |
| product_key | int NOT NULL | Yes | Product dimension key matched on `silver.crm_sales_details.sls_prd_key` to product number; -1 when unmatched. |
| customer_key | int NOT NULL | Yes | Customer dimension key matched on `silver.crm_sales_details.sls_cust_id` to customer ID; -1 when unmatched. |
| order_date | date NULL | Yes | Order date from `silver.crm_sales_details.sls_order_dt`. |
| shipping_date | date NULL | Yes | Shipping date from `silver.crm_sales_details.sls_ship_dt`. |
| due_date | date NULL | Yes | Due date from `silver.crm_sales_details.sls_due_dt`. |
| sales_amount | int NULL | Yes | Sales amount from `silver.crm_sales_details.sls_sales`. |
| quantity | int NULL | Yes | Units sold from `silver.crm_sales_details.sls_quantity`. |
| price | int NULL | Yes | Unit price from `silver.crm_sales_details.sls_price`. |

The check fails for unknown or NULL dimension keys, mismatched sales row count or mismatched sales total. It does not prevent the loader from committing before the check runs.

### gold.dim_date

**Purpose:** Calendar for date analysis. **Grain:** one row per calendar day. **Primary key:** `date_key` (logical). **Foreign keys:** none declared. The gold load spans the minimum through maximum of order, shipping and due dates in silver. A separate semantic extension rebuilds it for whole calendar years of gold order dates and adds `month_start`; run that extension after every gold load.

| Gold column | SQL type | Hidden | Meaning and source or rule |
|---|---|---|---|
| date_key | int NOT NULL | Yes | Calendar day encoded as YYYYMMDD from `full_date`. |
| full_date | date NOT NULL | No | Generated calendar day, bounded by sales dates as described above. |
| year | int NOT NULL | No | Calendar year derived from `full_date`. |
| quarter | int NOT NULL | No | Calendar quarter derived from `full_date`, 1 to 4. |
| month_number | int NOT NULL | Yes | Calendar month number derived from `full_date`, 1 to 12; sorts Month Name. |
| month_name | varchar(20) NOT NULL | No | Month name from `DATENAME(month, full_date)`, subject to session language. |
| week_day_number | int NOT NULL | Yes | Day of week derived from `full_date`, Monday 1 through Sunday 7; sorts Week Day. |
| week_day_name | varchar(20) NOT NULL | No | Weekday name from `DATENAME(weekday, full_date)`, subject to session language. |
| month_start | date NULL | No | First day of the month derived from `full_date` by the semantic extension. The core loader does not populate it. |

### gold.ref_age_band

**Purpose:** Static age bands for measures using age at order date. **Grain:** one row per band, including Unknown. **Primary key:** no SQL constraint; `age_band` is a logical key in the supplied values. **Foreign keys:** none. This lookup has no relationship to Sales.

| Gold column | SQL type | Hidden | Meaning and source or rule |
|---|---|---|---|
| age_band | varchar(20) NOT NULL | No | Static band label, from Under 35 through 65 and over, plus Unknown. |
| age_band_order | int NOT NULL | Yes | Static sort order 1 to 6. |
| min_age | int NULL | Yes | Static inclusive lower age bound; NULL for Unknown. |
| max_age | int NULL | Yes | Static inclusive upper age bound; 120 for the oldest band, NULL for Unknown. |

### gold.ref_basket_type

**Purpose:** Static basket categories for order measures. **Grain:** one row per basket type. **Primary key:** no SQL constraint; `basket_type` is a logical key in the supplied values. **Foreign keys:** none. This lookup has no relationship to Sales.

| Gold column | SQL type | Hidden | Meaning and source or rule |
|---|---|---|---|
| basket_type | varchar(20) NOT NULL | No | Static label: Bike only, Bike + add-on, or Add-on only. |
| basket_type_order | int NOT NULL | Yes | Static sort order 1 to 3. |
| has_bike | bit NOT NULL | Yes | Static flag indicating the basket contains a bike. |
| has_addon | bit NOT NULL | Yes | Static flag indicating the basket contains an add-on. |
