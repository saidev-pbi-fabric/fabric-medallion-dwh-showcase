# Fabric App proposal: Bundle and Return Explorer

Date: 2026-12-19. Proposal only. No code, no build, no change to the model or report.

Tags: [live] read from the semantic model on 2026-12-19 with a read-only query; [docs] Microsoft Learn, linked in `docs/notes/fabric-app-idea-learn-checks.md`; [inferred] judgment.

## The idea in one paragraph

A private app that answers decision 2 from the business brief: should we offer accessories and clothing with every bike order, and do add-on buyers come back? The manager sees a grid of bike types against add-on types. Each cell shows how often that add-on sold in the same order as that bike. Clicking a cell opens the buyers behind it as a flow: what their first order held, whether they came back, and what their next order held. Country and year selections change both views at once.

## Why this idea, and not the others

Three ideas were tested against the same five rules before this proposal was written.

| Rule | Bundle grid + return flow (this) | Mover workbench (earlier idea) | Monthly market playback |
|---|---|---|---|
| Serves a decision in the business brief | Yes, decision 2 | Partly, growth review | Partly, decision 1 |
| Existing model can feed it with queries only | Yes [live] | Yes | Yes |
| Hard to do well in Power BI without new tables | Grid: only as a fixed matrix with one measure per add-on type (14), because the same Product column cannot sit on both axes [docs]. Flow: no native flow visual; a Sankey needs a custom visual [docs] | Untested | No: the native scatter play axis does it [docs] |
| The data shows a clear pattern | Yes [live], see below | Yes | Not checked |
| Shows in a 30-second demo | Yes | Yes | Yes |

The playback idea failed rule 3, so it was dropped. The workbench idea has an open question on rule 3. For this idea, Learn confirms that Sankey is a custom visual, not a native one. Learn guidance on role-playing dimensions points to a second table for the grid, but the fixed-matrix workaround is untested [unverified]. The app's advantage is a grid that follows the data, plus a flow view, with no model change. [inferred]

## What the data shows [live]

Query: 2013 orders and the full dated order history, read from the model on 2026-12-19. Aggregates only; no customer rows were saved. Script: `scripts/09_app/02_app_idea_checks_readonly.py`. Results: `docs/notes/fabric-app-idea-data.json`.

Parity check: the three first-basket groups below add up to 12,521 new buyers in 2013. The business brief records 12,521 [brief 2026-12-10]. They match.

Bundle grid, 2013:

- 85% to 90% of bike orders also held an add-on (Touring 88.9%, Mountain 89.5%, Road 85.3%).
- The add-on mix differs by bike type. Helmets sold in 41% of Touring bike orders and 33% of Road bike orders. Caps sold in 9% of Mountain bike orders.
- 38 of the 42 possible bike and add-on pairs sold at least once, so the grid is dense enough to read.

Return flow, new buyers in 2013:

| First order | Buyers | Came back | Rate |
|---|---|---|---|
| Add-on only | 8,844 | 1,849 | 20.9% |
| Bike + add-on | 3,260 | 73 | 2.2% |
| Bike only | 417 | 8 | 1.9% |

The table above gives each buyer a different time to come back (28 days to 13 months, because the data ends on 2014-01-28). A fair check uses the same window for every buyer. Buyers whose first order was on or before 2013-10-30, counted for 90 days:

| First order | Buyers | Came back within 90 days | Rate |
|---|---|---|---|
| Add-on only | 7,500 | 826 | 11.0% |
| Bike + add-on | 2,414 | 12 | 0.5% |
| Bike only | 297 | 1 | 0.3% |

- The gap holds in the fair window: add-on-only buyers came back about 20 times as often as bike buyers.
- None of the 8,844 add-on-only buyers bought a bike in any later order up to the end of the data. Here and above, "later order" means an order on a later date; a second order on the same day does not count.
- The 304-buyer cell example in the sketch uses the full history view (all 2013 first orders, all later dates), not the 90-day window.
- Checks: no order number has two customers or two dates. The categories are Bikes, Accessories and Clothing, so "add-on" means Accessories or Clothing.

What this means for decision 2 [inferred]: in this data window, the add-on range brings repeat orders but no later bike sales. Bundling add-ons with bikes is already the norm (85% to 90% of bike orders). The open choice is which add-ons to put with which bike type.

Limits of the finding: the data ends 13 months after the add-on range started, so a longer route from add-on to bike cannot be seen. The data is a sample dataset for learning. "Came back" here is not the same as the model's `Add-on Return Rate` measure, which uses a different group of buyers.

## Screen sketch

```
+------------------------------------------------------------------+
| Bundle and Return Explorer        Year [2013]   Country [All]    |
+------------------------------------------------------------------+
| ADD-ON IN SAME ORDER       | 2013 NEW BUYERS, FIRST ORDER HELD   |
|            Road Mtn  Tour  | THE PAIR (full history view)        |
| Helmets     33%  27%  41%  |  Touring + Helmets: 304 buyers      |
| Bottles     24%  27%  26%  |    -> came back:      0             |
| Tires       22%  26%  14%  |    -> did not:      304             |
| Caps        10%   9%  16%  |                                     |
| ...                        |  Sales | Orders | Buyers | Attach % |
+------------------------------------------------------------------+
| Note: buyers who joined late in 2013 had less time to come back. |
+------------------------------------------------------------------+
```

30-second demo:

1. Open the app. The grid shows 2013, all countries.
2. Click the Touring and Helmets cell (41%). The right panel shows the 304 new buyers whose first order held that pair: none came back.
3. Click "Compare: add-on only first orders" (Country still All). The panel shows that 11% of these buyers came back within 90 days, and none bought a bike later.
4. Change Country to Australia. Both the grid and the flow update (Australia numbers not checked yet).

The demo times are a target, not a measured result.

## Data behind each part

| Part | Existing fields and measures | Computed in the app | Needs validation |
|---|---|---|---|
| Grid cells | `Sales[Order Number]`, `Product[Category]`, `Product[Subcategory]`, `Date[Year]`, `Customer[Country]` | Orders per bike and add-on pair, divided by orders per bike type | Cell counts against a SQL query on the gold layer |
| Flow | `Sales[Order Number]`, `Sales[order_date]`, hidden customer key, `Product[Category]` | First order basket, came back or not, next order type | Totals equal `New Buyers` (12,521 for 2013) |
| Totals | `Sales`, `Orders`, `Buyers`, `New Buyers`, `Add-on Return Rate`, `Basket Orders` | None | Match the model to the unit |

Additive measures are optional, not required. The app computes the pairs and the flow from query results, so the model stays unchanged.

## What the model cannot answer

- Price or discount effects on bundling: no discount or price history.
- Margin per bundle: product cost is on the current row only.
- Why a buyer did not come back: no marketing, survey or service data.
- Long-term return: the data ends on 2014-01-28. The app uses the fixed 90-day window by default, so every buyer in a group has the same time to come back.
- Undated lines: 19 lines have no order date and are left out of the flow. They do not change the counts above in a visible way. [inferred]

## Privacy

The app uses the hidden customer key to link orders to buyers. It shows counts only, never names or customer numbers. The model has no security roles, so access to the app must stay limited to people who may see all countries.
