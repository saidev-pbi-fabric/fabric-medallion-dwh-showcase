# Business problem for Step 6: sales performance review

Status: DECIDED 2026-12-10 (see section 8). This page is the brief that the report mock-up (item 3), the semantic model (item 4) and the Power BI report (item 5) build against.

Real project practice, not course shortcuts. Before anyone designs a page or writes a measure, a real project writes down who asks, what they decide, and which numbers prove the answer. This page does that, and section 6 gives the numbers that later steps test against.

## 1. Requester

The requester is a role we made up for this learning project. No real person asked for this report.

- Role: Sales Director of a company that sells bicycles, accessories and clothing in six countries.
- Audience: the Sales Director and the country sales managers.
- Use: a monthly sales review and a yearly planning meeting.

## 2. Problem

"Sales grew almost three times in 2013. Our sales, customer and product data sit in two separate systems (CRM and ERP), so I cannot see in one place what drove the growth, which markets and products to back next year, and whether the new accessories and clothing range is worth the effort."

## 3. What the data already shows

All numbers were read live from the gold layer on 2026-12-10. The queries are in `sql/06_semantic/00_business_reference_readonly.sql` (Q1 to Q13). Amounts have no currency in the source data, so the report shows them without a currency sign.

- Sales were 7.08M in 2011, 5.84M in 2012 (down 17%) and 16.34M in 2013 (up 180%).
- Bikes drove the 2013 growth: bike sales went from 5.84M to 15.35M, 91% of the increase. New buyers rose from 3,225 in 2012 to 12,521 in 2013.
- Accessories and clothing first sold on 2012-12-28. In 2013 they brought 0.99M, about 6% of sales, but they are 75% of all sales lines.
- Sales per order fell from 3,193 (2011) to 1,787 (2012) and 768 (2013). No product got cheaper from one year to the next (Q11). Two changes explain the fall:
  - In 2012 cheaper bike models arrived. The lowest bike price went from 2,049 to 540 (Q12), so orders rose 48% while sales fell 17%.
  - In 2013, 11,581 orders held only accessories or clothing, at about 51 per order (Q13). Orders with a bike stayed near 1,624 per order. 88% of bike orders in 2013 (8,501 of 9,706) also held an accessory or clothing item.
- The United States and Australia each bring 31% of sales. Australia does it with less than half the buyers (3,591 against 7,482), so an Australian buyer spent about twice as much.
- Sales are spread over many customers. The largest customer holds 0.05% of sales, the top 10 hold 0.45% and the top 20% hold 66%. 63% of buyers ordered only once and bring 23% of sales.

## 4. Questions the report must answer

1. Trend. How do sales, orders, buyers and sales per order move by month and by year, 2011 to 2013? The report shows when the cheaper bike models (2012) and the accessories and clothing range (end of 2012) arrived, and splits orders into bike only, bike plus add-on, and add-on only. The reader then sees why sales per order fell.
2. Product mix. Which categories, subcategories, product lines and products bring the sales? How much do accessories and clothing add, in sales, in lines and in orders?
3. Markets. Which countries bring the most sales, buyers and sales per buyer, and how did each country grow from 2012 to 2013?
4. Customers. How many buyers come back for a second order, and how much of sales do repeat buyers bring? How many new buyers arrive each year? Concentration is shown as context.
5. Customer groups. How do sales split by gender, marital status and age band at the order date?

## 5. Decision the report supports

The report gives the sales history for three planning choices for next year:

- which countries to grow, comparing spend per buyer with the number of buyers,
- whether to offer accessories and clothing with every bike order, and whether add-on buyers come back,
- which bike lines and models sell best.

The report shows past sales only. Margin, stock and market size also matter for these choices, and the sources do not hold them (section 7).

## 6. Reference numbers [live 2026-12-10]

The DAX measures (item 4) and the report visuals (item 5) must return these numbers. A difference is a defect until explained.

Totals (all dates):

| Measure | Value |
|---|---|
| Sales | 29,356,250 |
| Orders | 27,659 |
| Sales lines | 60,398 |
| Buyers | 18,484 |
| Products sold | 130 |

By order year (Q1):

| Year | Months | Sales | Orders | Lines | Buyers | Sales per order |
|---|---|---|---|---|---|---|
| 2010 (29 to 31 Dec only) | 1 | 43,419 | 14 | 14 | 14 | 3,101 |
| 2011 | 12 | 7,075,088 | 2,216 | 2,216 | 2,216 | 3,193 |
| 2012 | 12 | 5,842,231 | 3,269 | 3,397 | 3,255 | 1,787 |
| 2013 | 12 | 16,344,878 | 21,287 | 52,782 | 17,427 | 768 |
| 2014 (1 to 28 Jan only) | 1 | 45,642 | 871 | 1,970 | 834 | 52 |
| No order date | | 4,992 | 15 | 19 | 15 | 333 |

Orders by basket type (Q13). An order's basket type uses all its lines. Sales count each line in its own order year, so the year totals match Q1. 13 orders have both dated and undated lines, so they count once in each of those groups.

| Year | Basket | Orders | Sales | Sales per order |
|---|---|---|---|---|
| 2011 | Bike only | 2,216 | 7,075,088 | 3,193 |
| 2012 | Bike only | 3,207 | 5,731,962 | 1,787 |
| 2012 | Bike + add-on | 62 | 110,269 | 1,779 |
| 2013 | Bike only | 1,205 | 1,847,679 | 1,533 |
| 2013 | Bike + add-on | 8,501 | 13,910,920 | 1,636 |
| 2013 | Add-on only | 11,581 | 586,279 | 51 |

By category (Q3 and Q4):

| Category | Sales | Share | Lines | Sales 2012 | Sales 2013 | First sale |
|---|---|---|---|---|---|---|
| Bikes | 28,316,272 | 96.5% | 15,205 | 5,839,443 | 15,353,707 | 2010-12-29 |
| Accessories | 700,262 | 2.4% | 36,092 | 2,146 | 667,431 | 2012-12-28 |
| Clothing | 339,716 | 1.2% | 9,101 | 642 | 323,740 | 2012-12-28 |

By product line (Q5): Road 14,622,850; Mountain 10,250,982; Touring 3,879,135; Other Sales 603,283.

Top product (Q6): Mountain-200 Black- 46, 1,373,454.

By country (Q7):

| Country | Sales | Share | Orders | Buyers | Sales per buyer |
|---|---|---|---|---|---|
| United States | 9,162,327 | 31.2% | 9,230 | 7,482 | 1,225 |
| Australia | 9,060,172 | 30.9% | 6,718 | 3,591 | 2,523 |
| United Kingdom | 3,391,376 | 11.6% | 3,031 | 1,913 | 1,773 |
| Germany | 2,894,066 | 9.9% | 2,484 | 1,780 | 1,626 |
| France | 2,643,751 | 9.0% | 2,484 | 1,810 | 1,461 |
| Canada | 1,977,738 | 6.7% | 3,375 | 1,571 | 1,259 |
| n/a | 226,820 | 0.8% | 337 | 337 | 673 |

Customers (Q8 and Q9):

| Measure | Value |
|---|---|
| Largest customer | 13,294 (0.05%) |
| Top 10 customers | 132,023 (0.45%) |
| Top 1% of customers (184) | 1,641,860 (5.6%) |
| Top 20% of customers (3,696) | 19,491,417 (66.4%) |
| Buyers with one order | 11,619 (62.9%), sales 6,747,035 (23.0%) |
| New buyers by first order year | 2010: 14, 2011: 2,216, 2012: 3,225, 2013: 12,521, 2014: 506 (2 buyers have no dated order) |

## 7. Scope, rules and data limits

Rules for the semantic model, updated 2026-12-10.

- Time window. The Date table spans 2010-01-01 through 2014-12-31. Trend visuals show January 2011 through December 2013 on an ascending Month Start axis or by year. December 2010 (3 days) and January 2014 (28 days, no bike sales) are partial, so trend visuals leave them out. Total cards and the product, country and customer visuals show all dates. The report must not use a page-wide date filter for the window, because that would also cut the totals.
- Lines with no order date (19 lines, 4,992, in 15 orders) count in all-date totals and in product, country and customer visuals. They do not show in time visuals. 13 orders have both dated and undated lines, so order counts by date bucket do not add up to the all-date order count.
- New buyers have activity in the selection and a first dated order within the selected dates. The first dated order can be for any product. The customer create dates (2025-10-06 to 2026-01-27) come after all sales, so they cannot mark when a customer started. The 2 buyers with no dated order count in all-date buyer totals only.
- Repeat buyer means 2 or more orders over the full history, not inside the selected period.
- YoY coverage. Both the selected dates and their prior-year dates must fall inside the global range of dated sales (2010-12-29 through 2014-01-28). YoY is blank for a blank current measure or when the date selection includes the undated member. Prior-year amounts can show partial data. The date shift preserves gaps in a selection and maps a full February to a full February.
- Buyer concentration. Rank buyers by sales and break ties by ascending customer key. Top 10 takes up to ten buyers. Top 20% rounds down and takes at least one buyer when the selection has buyers.
- The concentration line uses the same ranking and cutoff rule at each positive whole percentage. It starts at 0% of sales and reaches 100% at the full buyer set.
- Buyers Prior Year and Sales per Order Prior Year need dated sales coverage for both periods and a value for the current period in the selected slice.
- Add-on return. Buyers in the selection qualify when they have a dated Accessories or Clothing purchase in their full history. Return activity needs a later order date. The rate is 0% for a populated cohort with no returns and blank for an empty cohort. Buyers who first purchase later have less time to return.
- Age band uses age at the order date. Feb 29 birthdays age up on Feb 28 in non-leap years. Missing order or birth dates and ages outside 0 to 120 go to Unknown.
- Scope Age Band slicers to Age Band Sales and Age Band Buyers visuals. Scope Basket Type slicers to Basket Orders, Basket Sales and Basket Sales per Order visuals.
- Prep data for AI. Limit the schema to the five questions and scope specialized measures to their groups. Default unspecified annual comparisons to 2013 versus 2012. Use sales per order for average order value. Ask for units or lines per order when basket size is ambiguous, and sales or units for "sold the most". Filter the yearly verified answer to 2011 through 2013 and use counts for the basket answer.
- Deployment. Parameterize the OneLake binding per stage, validate TMDL and run Best Practice Analyzer in CI, frame after gold publishes, and smoke-test referential integrity.
- Unknown groups stay visible: country n/a (871 lines, 226,820), gender n/a (33 lines), category n/a (7 products, none sold). Nothing is hidden or dropped.

Out of scope, with the reason:

- Margin and profit. The product table keeps current rows only (gold decision 5). 26,656 sales lines come from before the current product row starts, and 148 more from the same day. The cost on the current row is not proven to be the cost at the time of sale, so a margin number could look exact and still be wrong. Phase 2 (product history) can make it possible.
- Targets and budget. No target data exists in the sources.
- Forecasts. Three full years give too few points for a forecast we would trust.
- Returns, discounts and shipping performance. The sources hold no returns or discounts. Every line with both dates (60,379) shipped exactly 7 days after the order, so shipping time gives no signal.
- Stock and market size. The sources hold neither.

## 8. Decision

| Item | Decision | Saidev's words | Date |
|---|---|---|---|
| 2 Business problem | Claude decided, on Saidev's delegation: this page as written, after an independent Codex review of every claim (fixes applied, numbers re-checked live). It replaces the first draft, which had four questions and said 2013 was the only full year. That was wrong: 2011, 2012 and 2013 are all full years. | "I want u to be the judge of it ... so that u can have a rock solid and potrayable case and details based on the existing data" | 2026-12-10 |
