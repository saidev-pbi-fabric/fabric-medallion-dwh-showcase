# Step 8 matrix baseline notes

The SQL computes eight measures for each requested state from the pinned gold snapshot. It returns three result sets. A is 2013 across all countries, B is 2012 across all countries, and C is 2013 for United States customers. The prior period keeps the same country selection. One fact row is one sales order line.

## Measures and comparison

SQL does not explicitly round. Compare sales, orders and buyers exactly, including NULL against model blank. Compare sales per order and each YoY ratio with an absolute tolerance of 0.000001 in the underlying value, with NULL matching blank only. YoY values are ratios, so 0.000001 is 0.0001 percentage points. The model formats sales and sales per order as whole currency units, counts as whole numbers, and YoY as percentages to one decimal place. Display rounding is a separate report check. Decimal division has finite SQL precision, so retain the tolerance rather than comparing ratio strings.

| Measure | Formula and gold columns | Blank rule |
| --- | --- | --- |
| Sales | Sum `gold.fact_sales.sales_amount`. | NULL when no selected non-NULL amount exists. |
| Orders | Distinct `gold.fact_sales.order_number`, counting a NULL as one distinct blank when present. | NULL when there are no selected fact rows. |
| Buyers | Distinct `gold.fact_sales.customer_key`, counting a NULL as one distinct blank when present. | NULL when there are no selected fact rows. |
| Sales per Order | Sales divided by Orders, using the columns above. | NULL if Sales is NULL or Orders is NULL or zero. |
| Sales YoY % | (Current Sales minus prior Sales) divided by prior Sales, using `sales_amount`. | NULL if current Sales is NULL, coverage fails, or prior Sales is NULL or zero. |
| Orders YoY % | (Current Orders minus prior Orders) divided by prior Orders, using `order_number`. | NULL if current Orders is NULL, coverage fails, or prior Orders is NULL or zero. |
| Buyers YoY % | (Current Buyers minus prior Buyers) divided by prior Buyers, using `customer_key`. | NULL if current Buyers is NULL, coverage fails, or prior Buyers is NULL or zero. |
| Sales per Order YoY % | (Current Sales per Order minus prior Sales per Order) divided by prior Sales per Order, each Sales per Order being Sales divided by Orders for that year, using `sales_amount` and `order_number`. | NULL if current Sales is NULL, current or prior Orders is NULL or zero, prior Sales is NULL, coverage fails, or prior Sales per Order is zero. |

The ratio tolerance and no-rounding rule apply to each ratio above; counts and sales use exact comparison. The year selection uses `gold.dim_date.year` and `gold.dim_date.full_date` joined to `gold.fact_sales.order_date`. State C joins `gold.dim_customers.customer_key` to `gold.fact_sales.customer_key` and filters `gold.dim_customers.country`. The coverage gate uses the global minimum and maximum non-NULL `gold.fact_sales.order_date`, without a country filter: the first selected date shifted back one year must be on or after the minimum, and the last selected date must be on or before the maximum. Missing selected dates or missing global coverage yield blank YoY values.

## Conditions and possible differences

- Verify that each selected and prior year has every calendar day exactly once in `gold.dim_date`, that `year` matches `full_date`, and that the deployed model and its date relationship match the repository. The SQL uses the entire prior calendar year. The model shifts selected dates, including leap-day handling; the two agree for complete calendar years. Missing or duplicate dates can change results or multiply SQL rows. A selected year with no dates gives blank base measures and YoY.
- Check fact-to-date and customer relationship integrity and dimension key uniqueness before comparing, as required by the plan. A dated fact with no matching date is excluded from the selected years. Unmatched or NULL customer keys remain in all-country states; the United States join excludes them. Duplicate customer keys can multiply state C rows. Model relationship errors or unknown-member behavior may differ.
- The fact definition declares `customer_key` non-NULL. The loader maps unresolved customers to an unknown key, which counts as one buyer in all-country states if present. A true NULL key would also count as one blank buyer in the model and SQL. Unknown-key country classification controls inclusion in state C. The same distinct-blank rule applies to nullable order numbers. Check actual keys and country values on the pinned snapshot.
- SQL and model string comparisons may use different collation, case, accent, or trailing-space rules for order numbers and country. Check those values and effective comparison settings if results differ.
- The SQL coverage bounds come from all fact dates, including dates without a matching date dimension row, as in the model's unfiltered sales-date bounds. The model also excludes a selected blank date from YoY; a normal year filter on a valid date dimension excludes that blank. Verify the actual filter context.
- The SQL uses whole calendar-year selections and no other report, page, visual, security or model filters. DirectLake refresh, security context, snapshot changes, model deployment differences, or additional filters can produce different results. Bind the SQL and model evidence to the same snapshot and refresh. Validate the live warehouse schema and SQL execution before using the outputs; these queries have not been run.
- The course uses full reloads and local SQL Server loading. This project uses Fabric and physical gold tables. These baselines test a pinned snapshot and do not establish production scale or availability.

## Open questions

- RESOLVED 2026-12-14 by Claude: the work order said seven by mistake. The plan matrix has eight measures (24 comparisons). Claude added the eighth column `sales_per_order_yoy_pct` to all three queries: ((current sales per order) minus (prior sales per order)) divided by prior sales per order, blank when either year has no sales or orders, same coverage gate as the other YoY columns. Codex did not review this column yet; the independent review must cover it.
- Confirm the deployed model, relationships, full date dimension, SQL and model collation behavior, country mapping, row-level security context, and matching snapshot and refresh. These cannot be established from the repository definitions alone.
- Confirm the proposed ratio tolerance with the reviewer before comparisons. If model numeric representation or SQL decimal precision exceeds it, investigate the difference and agree an evidence-based tolerance before judging the comparison.
