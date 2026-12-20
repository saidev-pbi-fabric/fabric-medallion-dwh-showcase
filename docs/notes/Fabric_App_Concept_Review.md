# Fabric App concept review

Date: 2026-12-19

Sources used: `docs/notes/Fabric_App_Discovery_Brief.md`; the model TMDL in `fabric/sm_dwh_sales.SemanticModel/definition/`; the report PBIR in `fabric/rpt_sales_review.Report/definition/`; `docs/notes/fabric-app-bipark.md`; and the Microsoft Learn pages linked below. The local definitions are a snapshot, not a comparison with the live service. The BiPark page could not be read; the local note also could not verify its contents. The list, detail and timeline idea below is based on the owner's description, not a verified example. [notes]

Tags: [fact] means a repo file; [docs] means Microsoft Learn, linked at the claim; [notes] means an earlier note; [inferred] means judgment or proposed behavior; [unverified] means a capability claim not confirmed by Learn. Proposed measures are explicitly marked and do not yet exist.

[inferred] Verdict: test one unresolved interaction first. An improved Power BI report could cover most of this task. The case for a private app depends on whether managers benefit enough from retaining two independently explored movers on one screen.

## 1. Screen sketch and 30-second demo

[inferred] Each panel owns its mover and breakdown selection. The ranked list stays visible. The timeline represents monthly sales, not events or a causal explanation. Labels below are described outside the sketch to keep the sketch plain.

```
+-------------------------------------------------------------------+
|                                                                   |
|  +----------------+  +--------------------+  +-----------------+  |
|  |                |  |                    |  |                 |  |
|  | > ------------ |  | ------------------ |  | --------------- |  |
|  |   ------------ |  | ------------------ |  | --------------- |  |
|  |   ------------ |  |                    |  |                 |  |
|  |   ------------ |  | ----  ----  ----   |  | ---- ---- ----  |  |
|  |   ------------ |  |   >---->---->----  |  |  >---->---->--  |  |
|  |                |  |                    |  |                 |  |
|  +----------------+  +--------------------+  +-----------------+  |
+-------------------------------------------------------------------+
```

[inferred] The left column is the ranked list, the middle panel is investigation A, and the right panel is investigation B. The initial state is 2013, all countries, product movers, ranked by signed change. The manager can also switch the ranking to countries. Each panel displays the mover name, period, current and prior sales, change, percentage where valid, a breakdown, and a monthly trace. A visible selection and text labels carry meaning without relying on color.

1. Click a product row. Panel A opens beside the still visible list, showing its sales, prior sales and change with a country breakdown.
2. Click a country within panel A. Its monthly trace and values change to that product and country. The list and the global year remain unchanged.
3. Click the pin control on another product row. Panel B opens for that product, while panel A retains its product, country, trace and values.
4. Click a different country inside panel B. Panel B updates independently; panel A remains visible and unchanged. Both panels show the shared year and their own selections.

[inferred] The interaction target is four clicks from the stated starting state. The prototype must make pinning a second row distinct from replacing panel A, show loading and blank states, and allow either panel to be cleared. It must not imply that a breakdown proves a cause.

## 2. Data behind each interaction

[fact] Existing measures are in `fabric/sm_dwh_sales.SemanticModel/definition/tables/Sales.tmdl`. Field names below are qualified by table. A proposed measure is a design candidate, not an existing field. No values have been queried.

| Interaction | Existing measures and fields | Additive measure proposed | What needs validation | What the model cannot answer |
| --- | --- | --- | --- | --- |
| Rank countries or products for a selected year | `Sales Change`, `Sales`, `Sales Prior Year`, `Sales YoY %`; `Customer[Country]`, `Product[Product Name]`, `Date[Year]` | Proposed `Mover Rank`: rank nonblank signed `Sales Change` within the chosen dimension, with a deterministic name tie break. Optional if sorting results suffices. | Define gainers versus decliners, ties, blank values, unknown country, and whether a product name uniquely identifies the item. `Top Mover Change` is fixed to three gainers and three decliners; it is not a general ranking. | Why customers changed behavior, or whether change met a target. |
| Open a mover and compare periods | `Sales`, `Sales Prior Year`, `Sales Change`, `Sales YoY %`; `Date[Year]`, `Customer[Country]`, `Product[Product Name]` | None. | Keep the identical filter context and display raw values with the rounded values. `Sales Change` tests coverage across all products and customers; a missing current product can show a full prior loss. `Sales YoY %` can be blank even when prior sales exists. Do not replace blanks with zero. | Price history, discounts, margin, stock, targets or marketing effects. |
| Split a country mover by product or a product mover by country | `Sales Change`, `Sales`; `Customer[Country]`, `Product[Category]`, `Product[Subcategory]`, `Product[Product Name]` | None. | Show the dimension, parent selection and period; reconcile the displayed children to the parent, accounting for blanks and filtering. Product attributes describe current rows, not historical changes. | Causation, historical category changes and changes in price or stock. |
| Inspect basket mix | `Basket Orders`, `Basket Sales`, `Basket Sales per Order`; `Basket Type[Basket Type]`, `Customer[Country]`, `Date[Year]` | Proposed `Basket Order Share`: basket orders for the selected type divided by basket orders across all types in the same other context. | Basket type is assigned from all lines of an order across all dates. Check denominator, country and date context. Do not present ordinary `Sales Change` as filtered by the disconnected basket table. | Margin, discount or whether bundling caused repeat purchases. |
| Inspect buyer mix | `Buyers`, `Repeat Buyers`, `Repeat Buyer Sales %`, `New Buyers`; `Customer[Country]`, `Date[Year]`, `Product[Product Name]` | None. | Repeat means at least two orders over full history, not two in the selected year. A new buyer's first dated order can be for any product; validate interpretation before a product-level claim. Buyer counts need not add across months. | Customer intent or campaign attribution. |
| Choose month within either panel | `Sales`, `Sales Prior Year`, `Sales Change`, `Sales YoY %`; `Date[Year]`, `Date[Month Name]`, `Date[Month Number]` | None. | Check month ordering and exact date filters, including partial coverage, leap dates and undated lines. Keep panel selections separate; do not sum monthly distinct buyers. | A forecast or a complete annual comparison for an incomplete period. |
| Compare the two open investigations | `Sales`, `Sales Prior Year`, `Sales Change`, `Sales YoY %`; the selected `Customer[Country]` or `Product[Product Name]` and `Date[Year]` | None for two independent result sets. | Both panels must preserve their own context, while the year is shared. Validate query response, access, blanks, ties and identical formatting against the model. | A causal explanation for a difference between movers. |

[fact] `Age Band[Age Band]` and `Basket Type[Basket Type]` are disconnected. Use `Age Band Sales` and `Age Band Buyers` for the former and the basket measures for the latter. They do not filter general sales measures. [inferred] A basket or age comparison needs its own valid calculation and denominator, rather than a label applied to an unrelated measure.

[fact] The model has no validated historical price, discounts, margin, stock, targets or marketing data. It can describe where and when sales moved and associated buyer or basket composition; it cannot establish why the movement happened. The source does not establish a currency even though some model formats use a currency symbol. Label values accordingly and confirm presentation with the owner.

## 3. Power BI first

[fact] Year and Country slicers are synced across both pages, Year is preselected to 2013, and the report has no drillthrough or bookmarks.

[inferred] Start by simplifying the existing Growth page: keep its country change and product movers, then add a detail page or a dedicated comparison page with a ranked table, a small monthly trend and visible current and prior values. Keep the existing two pages and measures unchanged; treat this as a proposed additive report design. A country or product selection should lead to an explicit follow-up question, and the panel title should show the active item and filters. Use a table for exact comparisons and a line for months. Confirm readable labels, keyboard access, focus order, and non-color cues with a rendered report and a manager. The local design checklist calls for matching visuals to the decision, defining baselines, and testing navigation; no render or live interaction was available here. [fact]

[docs] A [drillthrough page](https://learn.microsoft.com/power-bi/guidance/report-drillthrough) can open filtered detail and provide a return route. A [report page tooltip](https://learn.microsoft.com/power-bi/create-reports/desktop-tooltips) can show contextual detail on hover, but Learn says it is not interactive, so it cannot hold a multi-step investigation. [Sync slicers](https://learn.microsoft.com/power-bi/visuals/power-bi-visualization-slicers#sync-and-use-slicers-on-other-pages) carry shared period selections across pages. [Report and personal bookmarks](https://learn.microsoft.com/power-bi/explore-reports/end-user-bookmarks) save and restore a page state.

[docs] A [field parameter](https://learn.microsoft.com/power-bi/create-reports/power-bi-field-parameters) can switch a visual's dimension or measure, subject to its model and authoring prerequisites. A [button slicer](https://learn.microsoft.com/power-bi/visuals/power-bi-visualization-button-slicer) can make those choices visible. [Visual calculations](https://learn.microsoft.com/power-bi/transform-model/desktop-visual-calculations-overview) operate in a visual's context, so validate their results and do not substitute them for shared model definitions without a reason. [TREATAS](https://learn.microsoft.com/dax/treatas-function-dax) applies a table's values as filters to another column. [inferred] Two disconnected selector tables and dedicated measures could give two side-by-side country or product selections; the full design needs a prototype. This option requires new tables as well as measures, so it is a separate model change outside the present constraint, not an available additive-measures-only solution.

[docs] [Edit interactions](https://learn.microsoft.com/power-bi/create-reports/service-reports-visual-interactions?tabs=powerbi-desktop) controls how visuals on a page affect each other. [inferred] Within the present constraints, two separately scoped controls and carefully designed interactions may support side-by-side analysis. The two-panel Power BI layout is untested; preserving independent drill paths and populating either panel from a list row need a prototype. The app's proposed gain is fewer context switches and less reconstruction of panel A while panel B is explored. Whether that saves meaningful time is unproven.

[docs] A [custom visual](https://learn.microsoft.com/power-bi/developer/visuals/) or [Power Apps visual](https://learn.microsoft.com/power-apps/maker/canvas-apps/powerapps-custom-visual) offers another route to custom interaction, subject to its own implementation, data and access limits. [Translytical task flows](https://learn.microsoft.com/power-bi/create-reports/translytical-task-flow-overview) are intended for actions such as updating data or triggering workflows; this read-only comparison does not require one. [inferred] None is automatically needed if the native prototype passes. If native controls fail, test a custom visual or app only after comparing its maintenance and access costs with the actual time saved.

[docs] Fabric Apps documents a [semantic model connector](https://learn.microsoft.com/fabric/apps/connectors) with delegated access; each caller needs the applicable model permissions, including Build. Its [overview](https://learn.microsoft.com/fabric/apps/overview) describes authenticated hosting and access to existing semantic models. [fact] The local model defines no security roles and exposes personal customer fields. [inferred] Private hosting alone is not a privacy decision: before any release, decide who may access the app and model and how those fields are protected. Confirm tenant availability, user permissions and behavior in the intended environment. No connection was made in this review.

## 4. One stronger alternative concept

[inferred] A country planning comparison may be stronger because it addresses an explicit decision that the existing report only partly supports. Put countries in a ranked table with `Buyers`, `Sales per Buyer` and `Sales Change`; let a manager select two countries and inspect product mix and month trends side by side. Offer `Add-on Return Rate` and `Basket Orders` as separate supporting views with their definitions visible. The return rate is affected by how long buyers have had to return. This concept requires neither write-back nor a new database, and an ordinary report page may be enough. Test it against the mover workbench with the same manager and a real question before choosing either design. Neither option can supply budgets, market size or a causal explanation from the current model. [fact]

## 5. Verdict

(c) test one unresolved interaction first. [inferred] Use the same predefined 2013 task and starting state with at least three intended managers or representative users for both tests.

1. Usability test: use an interactive mockup of the two-panel journey. Record whether each participant completes the task, the clicks used, and whether both panels retain their independent country selections and shared year. Pass if everyone completes the task in four clicks or fewer and identifies both contexts without prompting. Do not time data loads in the mockup.
2. Connected prototype test: connect the app prototype to the real model and compare it with a native Power BI prototype using the same task, identity, filters and refresh state. Measure elapsed time from the first selection until the second mover's detail is displayed, including loads; do not wait for a spoken comparison. Count each mouse click or equivalent tap that activates a control or selects an item, including navigation and corrections. Record each participant's clicks, elapsed time and retained state for both prototypes. Check displayed numbers and blanks against the model as described below.

Proceed with the app only if all participants complete its task with both contexts retained, its numbers and blanks match the model, and it either saves at least one click or 20% of median elapsed time against the native prototype, or retains a required selection that the native prototype loses. Compare median clicks across participants. Otherwise improve the native report. These thresholds are proposed, not observed results.

Before any build decision, define a reference query and compare unrounded results and blank status under identical identity, filters and refresh state. At minimum, check all of the following against the semantic model, then verify the displayed rounded values:

1. `Sales`, all countries for `Date[Year]` 2013 and separately for one `Customer[Country]`.
2. `Sales Change` for each `Customer[Country]` in 2013, including unknown or blank categories when present.
3. `Sales YoY %` for 2013 and its blank coverage behavior for 2011 and a period extending beyond the available history.
4. `Top Country` for 2013 under all countries, including the defined tie behavior.
5. `Products Declined` and `Products Compared` for 2013, with and without a country filter.
6. `Top Mover Change` for a qualifying product and a product outside the three gainers and three decliners; the latter must remain blank.
7. `Basket Orders` by `Basket Type[Basket Type]` and `Repeat Buyers` for a selected country and year, preserving their distinct definitions.
8. `Sales`, `Sales Prior Year` and `Sales Change` in both pinned panels, including a product with no current sales if such a case exists, plus a monthly slice.

[fact] No live data, render, tenant settings, accessibility behavior or manager timing was checked. [inferred] These checks are release evidence to collect later, not results of this review.
