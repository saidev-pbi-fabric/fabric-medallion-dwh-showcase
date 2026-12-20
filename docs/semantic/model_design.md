# Semantic model design: sm_dwh_sales (Step 6, item 4)

The 2026-12-10 review changes are ready for deployment and live verification. See [business rules](business_problem.md) and [AI setup](prep_data_for_ai.md).

## 1. What it is

- Fabric item: semantic model `sm_dwh_sales` (id in REFERENCES.md), workspace of the learning project.
- Storage mode: Direct Lake on OneLake. The model reads the gold Delta tables directly; there is no import copy to refresh on a schedule. A refresh only "frames" the latest table versions.
- Source of truth: the TMDL files in `fabric/sm_dwh_sales.SemanticModel/`. Changes go through the repo and the update script, never by hand in the service.

## 2. Tables

| Model table | Gold table | Role | Grain |
|---|---|---|---|
| Sales | gold.fact_sales | Fact, holds all measures | Sales order line (60,398) |
| Customer | gold.dim_customers | Dimension | Customer (18,485 incl. Unknown -1) |
| Product | gold.dim_products | Dimension | Current product (296 incl. Unknown -1) |
| Date | gold.dim_date | Date table (marked) | Day, 2010-01-01 to 2014-12-31 |
| Age Band | gold.ref_age_band | Lookup, no relationship | 6 bands |
| Basket Type | gold.ref_basket_type | Lookup, no relationship | 3 types |
| Buyer Rank | Standalone calculated table | Chart axis, no relationship | Whole percentages from 0 to 100 |

Relationships (many to one, single direction): Sales[order_date] to Date[Date]; Sales[customer_key] to Customer[customer_key]; Sales[product_key] to Product[product_key].

Names: business names for tables and visible columns (for example Product Line, Birth Date). The gold column names stay the source names, so lineage from model to warehouse stays visible in the TMDL.

## 3. Measures (32, all with descriptions)

| Folder | Measures |
|---|---|
| 1 Base | Sales, Orders, Sales Lines, Buyers, Units, Products Sold |
| 2 Ratios | Sales per Order, Sales per Buyer, Lines per Order, Sales Share |
| 3 Time | Sales Prior Year, Sales YoY %, Orders Prior Year, Orders YoY %, Buyers Prior Year, Sales per Order Prior Year |
| 4 Customers | Repeat Buyers, One-Order Buyers, Repeat Buyer Sales, Repeat Buyer Sales %, New Buyers, Add-on Buyers, Add-on Buyers Returned, Add-on Return Rate, Top 20% Buyers Sales %, Top 10 Buyers Sales %, Cumulative Sales Share by Buyer Rank |
| 5 Basket | Basket Orders, Basket Sales, Basket Sales per Order |
| 6 Age band | Age Band Sales, Age Band Buyers |

Business rules in the DAX (from `business_problem.md` section 7):

- Repeat buyer: 2 or more orders over the full history, whatever dates or products are selected.
- New buyers have sales activity in the current selection and a first dated order within the selected dates. The first order can include any product.
- Basket type: decided by all lines of the order; sales count only the lines inside the selection.
- Age is measured on the order date. Feb 29 birthdays use Feb 28 in non-leap years. Missing dates and ages outside 0 to 120 go to Unknown.
- Buyers Prior Year and Sales per Order Prior Year use the same period coverage and current-value checks as the YoY measures.

### Buyer concentration chart

Use `Buyer Rank[Buyer Rank Percent]` on the continuous X-axis and `[Cumulative Sales Share by Buyer Rank]` on the Y-axis. The native line chart needs an axis column, so Buyer Rank supplies the percentiles without reading any gold data. The measure ranks buyers in the current Date, Product and Customer selection. The all-date view includes undated sales, and its 20% point matches `[Top 20% Buyers Sales %]`. [Power BI line chart axes](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-customize-x-axis-and-y-axis)

### Disconnected slicers

In Edit interactions, scope Age Band to visuals that use Age Band Sales or Age Band Buyers by age band. Scope Basket Type to visuals that use Basket Orders, Basket Sales or Basket Sales per Order by basket type. Disable their interactions with totals, other visuals and each other's visuals. Date, Product and Customer filters still apply to both sets of measures.

## 4. Decisions (Claude, under delegation, 2026-12-10)

| Item | Decision | Why |
|---|---|---|
| Storage mode | Direct Lake on OneLake | Gold is already Delta tables in the warehouse; no copy, no import schedule |
| Age band and basket type | Two static lookup tables in gold plus DAX measures | Direct Lake reads its columns from the Delta tables, so a new per-row column belongs in gold, and we kept the Phase 1 gold load unchanged. Phase 2: compute both as gold columns |
| Measure home | All measures on Sales, in numbered display folders | Folders keep the field list readable without adding a measure table |
| Implicit measures | Off | Users and AI use named measures |
| Auto date tables | Off | One marked Date table |
| Authoring method | TMDL files plus the Fabric definition API (file mode) | The modeling tool's sign-in hung for over 5 minutes; file mode keeps the repo as the source of truth anyway |
| Measure name Units | Renamed from Quantity | The service rejects a measure with the same name as a column (quantity) |

Standalone calculated tables are supported in Direct Lake on OneLake. Calculated objects that reference Direct Lake data have preview restrictions. [Direct Lake overview](https://learn.microsoft.com/fabric/fundamentals/direct-lake-overview)

## 5. Tests and proof

The saved 2026-12-10 proof covers 28 checks against the earlier model definition. The updated read-only suite directly asserts all 32 measures, including the partial-period and slicer cases. Run it after uploading and framing the revised model. SQL reference queries are in the step 6 SQL folder.

## 6. Known limits

- Use Date[Month Start] in ascending order with a visual-level filter for 2011 through 2013. This gives 36 chronological months and preserves all-date totals on other visuals.
- Product cost is the current cost only, so there is no margin measure.
- With a lookup filter, basket and age band measures classify orders or lines at query time. The unfiltered paths use the base measures. Live timings are pending. [Performance check](performance_check.md)

## 7. Deployment

1. Parameterize the OneLake binding for each deployment stage. In CI, validate TMDL and run Best Practice Analyzer (BPA) before deploying.
2. After gold publishes, run the full-year calendar build and read-only calendar check. Repeat the calendar build after each gold reload before framing.
3. Upload the TMDL and wait for Direct Lake framing to complete. The update script waits for the specific upload and refresh operations.
4. Smoke-test referential integrity in the target. Verify that every nonblank fact order date and every customer and product key resolves, and confirm that undated sales remain in the all-date total.
5. Run the read-only measure tests and record the results.

[Direct Lake deployment](https://learn.microsoft.com/fabric/fundamentals/direct-lake-develop#use-m-parameters-with-deployment-pipelines) · [PBIP validation and BPA](https://learn.microsoft.com/power-bi/developer/projects/projects-build-pipelines) · [Direct Lake framing](https://learn.microsoft.com/fabric/fundamentals/direct-lake-how-it-works)
