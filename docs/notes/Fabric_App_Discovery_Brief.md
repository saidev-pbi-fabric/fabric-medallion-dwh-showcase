# Fabric App Discovery Brief: Sales model and Sales Review report

Date: 2026-12-19. Read-only discovery. Nothing in the model, the report or Fabric changed.

## How this brief was made

- Sources: the local TMDL files of the semantic model and the local PBIR files of the published report, as last saved in the repo on 2026-12-13. The live copies in Fabric were not compared with these files.
- The project's business brief (written 2026-12-10) gave the requester, the questions and the reference numbers. Numbers quoted from it are marked [brief 2026-12-10]. They were not queried again for this brief.
- Tags: [fact] means read from the model or report files. [brief] means taken from the business brief. [assumption] and [hypothesis] are my reading and need a check.

Aliases used in this brief:

| Alias | Means |
|---|---|
| Sales model | The Direct Lake semantic model behind the report |
| Sales Review | The published report (2 pages) |
| Draft report | An older 4-page report on the same model. It is a local draft and is not published. |
| Gold layer | The warehouse schema that the model reads from |
| Sales Director, country managers | The requester roles. Both are made up for this learning project. |

Left out on purpose: item IDs, workspace and folder names, connection details, lineage tags, raw rows, example customer or order values, and any URL.

## 1. Business context

[brief] A company sells bikes, accessories and clothing in six countries. Sales grew almost three times in 2013. Customer, product and sales data sit in two source systems (CRM and ERP), so nobody could see what drove the growth. Sales Review puts that history on one screen.

[brief] The Sales Director and the country sales managers read it in a monthly sales review and a yearly planning meeting.

[brief] It supports three planning decisions for next year:

1. Which countries to grow, comparing spend per buyer with the number of buyers.
2. Whether to offer accessories and clothing with every bike order, and whether add-on buyers come back.
3. Which bike lines and models sell best.

Assumptions and unknowns:

- [assumption] The country managers mainly read their own country. The report has a Country slicer but no per-country security, so every reader sees all countries.
- [unknown] Who acts on the findings, and in which tool. The report shows history only. Nothing in it records a decision or an owner.
- [unknown] How often the data refreshes in practice. The model is Direct Lake on the gold layer, and the history ends in January 2014, so the data looks static.
- [fact] The report shows past sales only. Margin, stock, targets and market size are not in the sources (see section 5).

## 2. Model map

[fact] The model reads the gold layer in Direct Lake mode, one model table per gold table. One small helper table (Buyer Rank) is calculated inside the model.

### Tables

| Table | Kind | One row means | Stable ID | Notes |
|---|---|---|---|---|
| Sales | Fact | One sales order line | Order Number (order); hidden keys to Customer and Product | 60,398 lines [brief]. Holds every measure. Amount, quantity and price columns are hidden; use the measures. |
| Customer | Dimension | One customer | Customer Number (business ID); hidden surrogate key | Country, Gender, Marital Status, Birth Date, first and last name. Key -1 is an Unknown row that no sales line uses. |
| Product | Dimension | One current product | Product Number (business ID); hidden surrogate key | Category, Subcategory, Product Line, Product Name. Current rows only, no history. Cost is hidden and out of scope. |
| Date | Dimension (marked date table) | One calendar day, 2010-01-01 to 2014-12-31 | Date | Calendar year only, no fiscal year. |
| Age Band | Disconnected lookup | One age band (6 rows, including Unknown) | Age Band | Not related to Sales. Works only with the Age Band measures. |
| Basket Type | Disconnected lookup | One basket type: Bike only, Bike + add-on, Add-on only | Basket Type | Not related to Sales. Works only with the Basket measures. |
| Buyer Rank | Disconnected helper | One whole percentage, 0 to 100 | Buyer Rank Percent | Axis for the cumulative buyer share line. |

### Relationships [fact]

All three are many-to-one, single direction, active:

- Sales (order date) to Date
- Sales (customer key) to Customer
- Sales (product key) to Product

There are no other relationships. Age Band, Basket Type and Buyer Rank are disconnected on purpose and filter through measure logic.

### Timestamps [fact]

- Order date: joins to Date. 19 lines (15 orders) have no order date [brief]. They count in all-date totals but not in time visuals.
- Ship date and due date: hidden. Every line with both dates shipped exactly 7 days after the order [brief], so these columns carry no signal.
- Customer create date: hidden. It falls after all sales, so it cannot mark when a customer started [brief].
- Dated sales run from 2010-12-29 to 2014-01-28 [brief]. 2011, 2012 and 2013 are the full years.

### Hierarchies [fact]

- Product Hierarchy: Category > Subcategory > Product Name.
- Calendar: Year > Quarter > Month Name > Date.

### Location fields [fact]

- Customer Country only (six countries plus n/a). There is no region, state, city or store field.

### Access restrictions [fact]

- The model files define no security roles. Any reader of the model can see every row.
- Customer first name, last name, birth date and Customer Number are visible (not hidden) to any model reader. The report itself does not show them. If a Fabric App opens the model to wider audiences, these fields need a decision: hide them, add a role, or accept the exposure.

## 3. Measures

The model has 58 measures in seven display folders. The 15 below are the most useful KPIs. Display helpers (colours, subtitle text, the per-year Sales 2011/2012/2013 lines, the compare label) are left out.

| # | KPI | What it means | Slice by | Watch out for |
|---|---|---|---|---|
| 1 | Sales | Sum of sales amount. The source has no currency. | Date, Customer, Product | The format string shows a $ sign. The business brief says amounts have no currency. |
| 2 | Orders | Count of distinct orders. | Date, Customer, Product | Order counts by year do not add up to the all-date total: 13 orders have dated and undated lines. |
| 3 | Buyers | Count of distinct customers who bought. | Date, Customer, Product | Distinct count, so it does not add up across months. |
| 4 | Sales per Order | Sales divided by orders (average order value). | Date, Customer, Product | Falls hard in 2013 because of add-on-only orders [brief]. Read it with the basket mix. |
| 5 | Sales per Buyer | Sales divided by buyers. | Customer Country, Date, Product | Needed for decision 1. Not in Sales Review. |
| 6 | Sales Share | Sales as a share of all customers and products for the same dates. | Customer, Product | Ignores basket and age filters. |
| 7 | Sales YoY % | Sales change against the same dates one year earlier. | Date (Year, Month), Customer, Product | Blank when either period falls outside dated sales coverage, so 2011 vs 2010 is blank. |
| 8 | Sales Change | Sales minus prior-year sales, in amount. | Country, Category, Product | Blank when the whole period has no valid comparison. A product with no current sales shows its full prior-year sales as a loss. |
| 9 | Orders YoY %, Buyers YoY %, Sales per Order YoY % | The same prior-year comparison for those three KPIs. | Date, Customer, Product | Same coverage rule as Sales YoY %. |
| 10 | Repeat Buyers and Repeat Buyer Sales % | Buyers in the selection with 2 or more orders over their full history, and their share of sales. | Date, Country, Product | "Repeat" uses the full history, not the selected period. |
| 11 | New Buyers | Buyers whose first dated order falls in the selected dates. | Date (Year, Month), Country | First order can be for any product. |
| 12 | Add-on Return Rate | Share of add-on buyers (accessories or clothing at any time) who ordered again later. | Country, Date | Buyers who first bought late have less time to return. Needed for decision 2. |
| 13 | Top 20% Buyers Sales % and Cumulative Sales Share by Buyer Rank | How concentrated sales are across buyers. | Date, Country, Product; Buyer Rank axis for the curve | Ranking ties break on the hidden customer key. |
| 14 | Basket Orders, Basket Sales, Basket Sales per Order | Orders and sales split by basket type. | Basket Type with Date, Country | Basket type uses all lines of an order, across all dates. Only these measures respond to the Basket Type table. |
| 15 | Age Band Sales and Age Band Buyers | Sales and buyers by customer age at the order date. | Age Band with Date, Country, Product | Only these measures respond to the Age Band table. A buyer can count in two bands. |

Growth helpers worth knowing: Top Country, Top Category, Top Decliner, Top Mover Change, Products Compared and Products Declined. They name or count the biggest movers for the current selection.

## 4. Current report: Sales Review

Two pages, joined by a page navigator. Report-level filters: none. Page-level filters: none. Drill-through pages: none. Bookmarks: none. Write-back or actions beyond page navigation: none.

### Page 1: Summary

- Purpose: show how sales, orders, buyers and order value moved for the chosen year, and why order value fell.
- Visuals:
  - Four KPI cards: Sales, Orders, Buyers and Sales per Order. Each card shows the prior-year % change and a "vs <year>" label.
  - Four small area charts (one per card) by month.
  - Line chart "Sales by month": one line per year for 2011, 2012 and 2013.
  - 100% stacked column chart "Basket orders by year": Bike only, Bike + add-on and Add-on only, 2011 to 2013.
  - Two subtitle lines that state the sales change and the order value change in words, in green or red.
- Filters:
  - Year slicer: the list holds 2011 to 2013, and 2013 is preselected.
  - Country slicer: hides n/a.
  - Both slicers sync with page 2.
- Interactions: the charts do not filter each other. The Year slicer does not filter the basket chart, so the chart always shows all three years.

### Page 2: Growth

- Purpose: show where the year-on-year growth came from.
- Visuals:
  - Cards: Sales Change with YoY %, Top Country with its share of growth, Top Category with its share of growth, and Products Declined with "of N products compared".
  - Waterfall chart: sales change by country.
  - Bar chart "Top movers": the 3 products that gained most and the 3 that lost most.
  - Subtitle in words: the top country and category gains, and the biggest decliner.
- Filters: the same synced Year and Country slicers. Visuals use default cross-filtering.

### What was not verified

- The live report in Fabric was not opened. This brief reads the repo copy from 2026-12-13.
- Tooltips, mobile layout and theme details were not reviewed.
- The Draft report has four pages (Overview, Products, Markets, Customers). It is not published and is not part of the current report.

## 5. Untapped potential

### Facts: in the model, not in Sales Review

- Business questions 2, 4 and 5 have no page. The business brief asks five questions: trend, product mix, markets, customers and customer groups. Sales Review covers trend and growth by country. No visual shows the category mix, repeat or new buyers, age band, gender or marital status, though the model has measures for all of them. The Draft report used most of these measures.
- Decision 2 has no number on screen. Add-on Return Rate, Add-on Buyers and Repeat Buyer Sales % answer "do add-on buyers come back?", and no published visual uses them.
- Decision 1 is half shown. The brief compares spend per buyer with the number of buyers in each country. Sales Review shows sales change by country, but not Sales per Buyer or Buyers by country.
- Unused measures: Sales per Buyer, Sales Share, Units, Products Sold, Sales Lines, Lines per Order, Repeat Buyers, One-Order Buyers, New Buyers, the Add-on set, the concentration set (Top 10, Top 20%, cumulative curve), Basket Sales, Basket Sales per Order, and both Age Band measures.
- Unused fields: Subcategory, Product Line, the Product Hierarchy, Quarter, Week Day, Gender, Marital Status and Order Number.
- No drill path. Both hierarchies exist, but no visual drills from Category to Product or from Year to Month, and no drill-through page goes from a country or product to its detail.

### Hypotheses: where a user likely leaves the report

- [hypothesis] Country planning. After the waterfall, a country manager needs a target or budget, so they likely move to a spreadsheet. The model has no targets.
- [hypothesis] Add-on bundling. Deciding to bundle add-ons with every bike needs the return rate and the basket mix side by side. Today the reader must ask an analyst or open the model.
- [hypothesis] Customer follow-up. 63% of buyers ordered only once [brief 2026-12-10], so a sales team would likely want a win-back list. The model can count these buyers but holds no contact or campaign data, so the user would go to the CRM. A Fabric App should not show names unless a role or a privacy decision allows it.
- [hypothesis] Product decisions. The top-movers chart names decliners, but the next question (drop, discount or restock?) needs stock and margin. The model does not hold them.

### What the model does not support

- Margin and profit. Product cost is on the current row only and is not proven for past sales.
- Targets, budgets and forecasts.
- Returns, discounts, stock, market size and shipping performance.
- Locations below country.
- Product history (price or category changes over time).
- Any write-back: no table stores a decision, comment, status or owner.

## 6. Constraints

- Keep all existing relationships and measures unchanged. This brief created and changed nothing.
- New measures may be proposed, not created. Candidates, for review only:
  - Sales per Buyer YoY %, to show decision 1 as a change.
  - Add-on Return Rate split by first add-on year, to take out the "less time to return" bias.
  - Share of orders by basket type, as one number for a card.
- Do not assume new source data, new model tables or a write-back store. A Fabric App that needs targets, decisions or comments must state that as a separate dependency and a separate decision.
- Disconnected tables (Age Band, Basket Type, Buyer Rank) must be used with their own measures only. Other measures ignore them.
- Any wider audience needs a decision on the visible customer personal fields (section 2) before release.
