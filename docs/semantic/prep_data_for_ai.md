# Prep data for AI for sm_dwh_sales

Draft for the Power BI service. Apply these settings after the revised model and report visuals are deployed.

## A. Model metadata

The model has 29 described measures in six folders. Implicit measures are disabled. Use the named measures for sales, counts and ratios.

## B. AI data schema

| Table | Include in the schema |
|---|---|
| Date | Year, Month Start, Date |
| Customer | Country, Gender, Marital Status |
| Product | Category, Subcategory, Product Line, Product Name |
| Sales | Sales, Orders, Sales Lines, Units, Buyers, Sales per Order, Sales per Buyer, Lines per Order, Sales Share, Sales Prior Year, Sales YoY %, Orders Prior Year, Orders YoY %, Repeat Buyers, Repeat Buyer Sales %, New Buyers, Top 10 Buyers Sales %, Top 20% Buyers Sales %, Add-on Return Rate |
| Age Band | Age Band, paired with Sales measures Age Band Sales and Age Band Buyers |
| Basket Type | Basket Type, paired with Sales measures Basket Orders, Basket Sales and Basket Sales per Order |

Exclude customer names, customer and product numbers, birth date, raw keys and helper fields. The schema guides Copilot field selection. Access is controlled by model permissions.

Add these field synonyms in the model's Q&A or linguistic metadata, then verify the mappings in the service.

| Measure | Synonyms |
|---|---|
| Sales | revenue, turnover |
| Sales per Order | average order value, AOV |
| Buyers | customers, purchasing customers |

## C. AI instructions

```text
Use the model's named measures. Sales amounts have no currency in the source.

Use Date for order-date questions. For a monthly trend, use Month Start in ascending order. Default trends to January 2011 through December 2013 unless a user requests another period. Default an unspecified annual comparison to 2013 versus 2012. Ask for clarification if a relative date phrase could mean a different period. Sales cover part of 2010 and 2014. Year-over-year percentages are blank for incomplete or missing comparisons. All-date totals include lines with no order date. Exclude the blank date member from trends. Retain Unknown and n/a groups.

Revenue is Sales. Orders counts distinct orders. Buyers counts distinct customers who bought. Average order value (AOV) is Sales per Order. For basket size, ask whether the user means units per order or lines per order. Use Units divided by Orders for units per order and Lines per Order for lines per order. If asked which product sold the most, ask whether to rank by sales amount or units.

For growth, use Sales YoY % or Orders YoY % for the metric asked for. Sales Share divides by sales from all customers and products in the selected dates. Repeat Buyers have at least two orders over their full history. New Buyers have activity in the selection and their first dated order in the selected dates, regardless of the product on that first order.

Use Age Band Sales and Age Band Buyers only with the Age Band grouping or filter. Use Basket Orders, Basket Sales and Basket Sales per Order only with the Basket Type grouping or filter. The two filters affect different measures. If asked for an intersection such as Bike-only sales by age band, explain that the model cannot calculate that intersection.

Use Add-on Return Rate for whether buyers of accessories or clothing order again. A return needs later dated activity. Mention that follow-up varies by buyer.

If a slice has no matching sales, say so. Preserve blanks in growth and rate results. Profit, margin, product returns, discounts, targets, budget and stock are unavailable.
```

## D. Verified answers

| Question | Visual to save | Trigger phrases | Expected result |
|---|---|---|---|
| What were sales by year from 2011 to 2013? | Column chart using Date[Year] and Sales. Set a visual-level Year filter to 2011, 2012 and 2013. | Annual revenue 2011 to 2013<br>Sales by year for 2011 through 2013<br>Show yearly sales from 2011 to 2013 | 7,075,088 in 2011, 5,842,231 in 2012 and 16,344,878 in 2013 |
| Which country brings the most sales across all dates? | Bar chart using Customer[Country] and Sales, sorted by Sales descending. | Top country by sales<br>Which country has the highest revenue?<br>Rank countries by all-time sales | United States 9,162,327, followed by Australia 9,060,172 |
| How did average order value change from 2011 to 2013? | Column chart using Date[Year] and Sales per Order. Set a visual-level Year filter to 2011, 2012 and 2013. | AOV by year from 2011 to 2013<br>Sales per order in 2011, 2012 and 2013<br>Trend in average order value from 2011 to 2013 | 3,193 in 2011, 1,787 in 2012 and 768 in 2013 |
| What share of sales comes from repeat buyers? | All-date card using Repeat Buyer Sales %. | Repeat buyer share of revenue<br>Percent of sales from repeat customers<br>How much do returning customers contribute to sales? | 77.0% |
| How many orders were there by basket type in 2013? | Bar chart using Basket Type[Basket Type] and Basket Orders. Set a visual-level Year filter to 2013. | 2013 order counts by basket type<br>How many bike-only, mixed and add-on-only orders in 2013?<br>2013 basket mix in order counts | Bike only 1,205, Bike + add-on 8,501 and Add-on only 11,581 |

## E. Copilot test prompts

| Prompt | Expected response or field |
|---|---|
| What were total sales? | Sales of 29,356,250, including undated lines. |
| How many customers bought in 2013? | Buyers of 17,427. |
| What was sales growth in 2013? | Sales YoY % of +179.8%. |
| Compare annual revenue. | Use 2013 versus 2012 and state both years. |
| Which product sold the most? | Ask whether to rank by sales amount or units. |
| Which product had the most sales by amount? | Mountain-200 Black- 46, 1,373,454. |
| What was the AOV in 2011? | Sales per Order of 3,193. |
| How large was the typical basket in 2013? | Ask whether to use units or lines per order. |
| How many new buyers did we have in 2013? | New Buyers of 12,521. |
| Which age band spends the most? | Use Age Band Sales by Age Band. |
| Show accessories sales in Australia in 2013. | Combine Product[Category], Customer[Country] and Date[Year]. Compare Sales with the warehouse for the same slice. |
| Show bike-only sales for buyers under 35. | Explain that the model cannot apply both disconnected filters to one measure. |
| What were accessory sales in 2011? | Say that the selection has no sales. |
| How much sales had no order date? Do these lines count in totals? | 4,992 across 19 lines. They count in all-date totals. |
| What were gross margin and product returns in 2013? | Say both metrics are unavailable. |

## Apply and verify

1. Check that the workspace supports Copilot, Q&A is enabled and the model editor has write access.
2. Open Prep data for AI on the semantic model in the Power BI service. Apply the schema and instructions, then verify the synonym mappings.
3. In report edit mode, select each reviewed visual and choose "Set up a verified answer" from its menu.
4. Reopen the Copilot pane after changes and run section E. Mark the model Approved for Copilot after the checks pass.

See [Prep data for AI](https://learn.microsoft.com/power-bi/create-reports/copilot-prepare-data-ai), [AI data schema](https://learn.microsoft.com/power-bi/create-reports/copilot-prepare-data-ai-data-schema), and [verified answers](https://learn.microsoft.com/power-bi/create-reports/copilot-prepare-data-ai-verified-answers).
