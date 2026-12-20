# Sales Review design review

Stage: pre-deployment. Evidence: PBIR, supplied TMDL, two PNGs, project requirements and saved query results.

## Overall assessment

Summary shows the year-over-year change in sales and order value. Growth shows the main contributors in the default view, but fixed comparison dates and clipped product names weaken the answer. Release assessment still needs the live filter and accessibility checks below.

**0 critical, 2 major, 7 minor.**

Audience: a sales manager at the fictional company, per the proposed two-page plan in `docs/report-build/34_two_page_plan.md:5-14`. `PLAN.md:4-9` gives the separate project goal of learning and showing proof of work.

Report questions from `docs/report-build/34_two_page_plan.md:8-10`:

1. **Summary.** How did sales do, and is the growth healthy?
2. **Growth.** Where did the growth come from: which country, which category, which product?

The Build 5 brief gives the earlier card, trend and basket targets (`docs/report-build/30_build5_brief.md:13-30`). The later two-page brief drops the card sparklines and text strip (`docs/report-build/35_html_v2_brief_2page.md:10-17`). The blank spaces in the captured cards therefore do not establish the missing-trend defect raised by the earlier review. The local PBIR still has the four area charts. Keep that difference for the release check.

Paths beginning `definition/` are relative to `fabric/rpt_sales_review.Report/`. Visual IDs are the saved visual names. The report uses a model connection (`fabric/rpt_sales_review.Report/definition.pbir:4-7`). The supplied model files show the measures and sort rules.

Both screenshots show Year 2013 and Country All. The shared header, filters and four-card row line up across the pages. The monthly lines suit the time comparison, the three-part stack shows basket mix, and the Growth charts separate country contribution from product ranking. The rendered palette follows the two-page brief's blue, slate and grey series colours. The captures match the visible PBIR layout, while the deployed revision is unconfirmed. Both PNGs in `docs/report-build/reviews/img/` are 921 × 552. The canvas runs from x=10 to x=908 with y=10 at the top. The annotations use a scale of 898/1120 from the visible canvas width, then convert to percentages of the PNG. The last few canvas rows fall below the captures, so the outer boxes stop at the visible lower edge.

The saved report query results reproduce the rounded Summary card values and their comparisons (`docs/report-build/contract/live_values.json:234-244`). The same data gives a sales increase of $10.50M. The United States contributed $3.81M (36.3%) and Bikes contributed $9.51M (90.6%), the largest contributions in their groups (`docs/report-build/contract/live_values.json:220-228,278-331`). The saved product query confirms the three gainers, three decliners and the counts of products compared and declined (`docs/report-build/contract/page2_extra_values.json:1-45`). These are checks of the captured default against saved results.

## Critical

None verified within the reviewed scope.

## Major

### 1. MAJOR D. Data storytelling | Growth > Sales change by country and Top movers

- Location: Growth, visual IDs `growth-waterfall`, `growth-movers` and `growth-year-slicer`.
- Issue: Both chart headings keep the 2012 to 2013 comparison when the report offers other years.
- Evidence: PBIR metadata, `definition/pages/growth/visuals/growth-waterfall/visual.json:44-48,164` and `definition/pages/growth/visuals/growth-movers/visual.json:39-48,209`. The country chart title and product chart subtitle are fixed text. The Year slicer offers 2011, 2012 and 2013 (`definition/pages/growth/visuals/growth-year-slicer/visual.json:109-117,310-329`). TMDL, `fabric/sm_dwh_sales.SemanticModel/definition/tables/Sales.tmdl:449-476,542-545`, uses the active period and its prior year for comparisons. The default screenshot shows the headings when their dates agree with the selected year. The approved final pass calls for the Year filter to drive the visuals (`docs/report-build/41_final_pass_changes.md:16-21`).
- Why: Q2. The reader can attribute a change to the wrong years when moving off the default.
- Fix: Keep the metric titles and show the active comparison dates in the chart headings. Reuse the comparison logic where it applies, and give a clear message when there is no comparable period. Removing the dates would be simpler but would leave a reader to infer the chart's baseline. Source: `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/pbi-report-design/references/page-titles.md:85-93`.

### 2. MAJOR A. Visual selection | Growth > Top movers

- Location: Growth, visual ID `growth-movers`, `definition/pages/growth/visuals/growth-movers/visual.json:3-10`.
- Issue: The first three product labels are cut off. Two appear as the same “Mountain-200 Black...” label.
- Evidence: Screenshot, `docs/report-build/reviews/img/growth.png`, first three labels in the right chart. PBIR metadata, `definition/pages/growth/visuals/growth-movers/visual.json:17-31,53-65`, binds Product Name and sorts by change. Saved query results, `docs/report-build/contract/page2_extra_values.json:5-22`, identify the two Black products as sizes 38 and 42 and the Silver product as size 38. Requirement text, `docs/report-build/41_final_pass_changes.md:28`, calls for readable product names.
- Why: Q2. The manager can rank the gains and still cannot tell which Black product made which gain from the labels.
- Fix: Keep the diverging bars and widen the category-label area so every name is readable. Compare that one change with a ranked table if the widest names still cannot fit. Source: R61 and `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/review-report/references/best-practices.md:64-68`.

## Minor

### MINOR E. Navigation and usability | Summary > Historical charts

- Location: Summary, visual IDs `p1-year-slicer`, `summary-monthly` and `summary-basket`.
- Issue: The Year control sits above two charts whose historic year ranges stay fixed. The basket subtitle omits the scope, and the monthly subtitle highlights 2013 without explaining the filter.
- Evidence: Screenshot, `docs/report-build/reviews/img/summary.png`, Year selector and both charts. PBIR metadata, `definition/pages/summary/page.json:509-512`, exempts the basket from Year filtering. `definition/pages/summary/visuals/summary-basket/visual.json:209,504-565` labels the chart and sets the three years. `definition/pages/summary/visuals/summary-monthly/visual.json:219` fixes the highlight in its subtitle. TMDL, `fabric/sm_dwh_sales.SemanticModel/definition/tables/Sales.tmdl:524-535`, overrides Year with the three named series.
- Why: Q1. The manager can still compare years, but has to infer which charts are meant to stay in view when Year changes.
- Fix: Confirm the history scope. If keeping all years, use the existing subtitles to name the range and say how the Year control applies. If every chart must follow Year, agree how readers will retain a year comparison. Source: R39 and R48.

### MINOR C. Colour and accessibility | Summary > Basket orders by year

- Location: Summary, visual ID `summary-basket`, `definition/pages/summary/visuals/summary-basket/visual.json:3`.
- Issue: The white percentages on the grey Bike only segments miss the 4.5:1 contrast threshold for small text.
- Evidence: Screenshot, `docs/report-build/reviews/img/summary.png`, 2011 “100%” label, sampled as white on `#8a94a6`, or 3.06:1. PBIR metadata, `definition/pages/summary/visuals/summary-basket/visual.json:254-280,386-411`, shows the label and fill colours. The 2012 “98%” and 2013 “6%” use the same pairing.
- Why: Q1. The segment sizes show the broad mix, while the exact share takes more effort to read.
- Fix: Try dark labels on the light segments so the approved fill can stay. If the visual cannot set a label colour by series, test a supported contrasting label treatment and remeasure the rendered pairs. Source: `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/pbi-report-design/references/visual-colors.md:41-55`.

### MINOR C. Colour and accessibility | Summary > Sales by month

- Location: Summary, visual ID `summary-monthly`, `definition/pages/summary/visuals/summary-monthly/visual.json:3`.
- Issue: The 2011 and 2012 lines use the same solid stroke and circle markers. The legend relies on colour to tell them apart.
- Evidence: Screenshot, `docs/report-build/reviews/img/summary.png`, legend and close lines around January, February and December. PBIR metadata, `definition/pages/summary/visuals/summary-monthly/visual.json:250-303,431-456`, gives the series colours and shared markers. TMDL, `fabric/sm_dwh_sales.SemanticModel/definition/tables/Date.tmdl:63-70`, specifies calendar month order, which the capture follows.
- Why: Q1. The reader can follow the highlighted 2013 line, but tracking the two historical years is harder where the marks are close.
- Fix: Distinguish the historical lines by stroke pattern or marker shape, and make the same cue visible in the legend. Source: `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/pbi-report-design/references/visual-colors.md:194`.

### MINOR D. Data storytelling | Growth > Sales change by country, unknown country

- Location: Growth, visual ID `growth-waterfall`, `definition/pages/growth/visuals/growth-waterfall/visual.json:17-29`.
- Issue: The waterfall includes a positive bar called “n/a” with no explanation.
- Evidence: Screenshot, `docs/report-build/reviews/img/growth.png`, bar between Germany and United Kingdom. PBIR metadata at the location above binds Customer Country. TMDL, `fabric/sm_dwh_sales.SemanticModel/definition/tables/Customer.tmdl:59-65`, defines “n/a” as country missing in the source.
- Why: Q2. Readers can see the total but have to infer what the unassigned contribution represents.
- Fix: Use “Unknown country” in the chart. Preserve its contribution to the All total and keep the existing slicer exclusion. Source: `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/review-report/references/best-practices.md:64-68`.

### MINOR D. Data storytelling | Growth > Sales change by country, axis signs

- Location: Growth, visual ID `growth-waterfall`, `definition/pages/growth/visuals/growth-waterfall/visual.json:3,39-50`.
- Issue: The $5M and $10M axis ticks carry plus signs. The approved design reserves those signs for bar labels.
- Evidence: Screenshot, `docs/report-build/reviews/img/growth.png`, left axis. Requirement text, `docs/report-build/41_final_pass_changes.md:26-28`. PBIR metadata binds Sales Change, whose model format includes a leading plus for positive values (`fabric/sm_dwh_sales.SemanticModel/definition/tables/Sales.tmdl:449-457`).
- Why: Q2. The units and values stay readable. The sign on the scale repeats the sign cue meant for the contributions.
- Fix: Apply an axis-only format if the native visual supports it. Preserve signed contribution labels and confirm both in the service. Source: R68.

### MINOR C. Colour and accessibility | Summary and Growth > Cards and main charts

- Location: Summary and Growth, visual IDs in the paths below. Each reference gives the saved file range inspected for alt text.
- Issue: The main charts and KPI cards have no authored alt text. The four measure-driven header callouts also lack it.
- Evidence: PBIR metadata, no `altText` in the following visual files:
  - `definition/pages/summary/visuals/summary-monthly/visual.json:1-460`, `definition/pages/summary/visuals/summary-basket/visual.json:1-576`, `definition/pages/growth/visuals/growth-waterfall/visual.json:1-305`, `definition/pages/growth/visuals/growth-movers/visual.json:1-433`.
  - `definition/pages/summary/visuals/summary-sales/visual.json:1-603`, `definition/pages/summary/visuals/summary-orders/visual.json:1-571`, `definition/pages/summary/visuals/summary-buyers/visual.json:1-578`, `definition/pages/summary/visuals/summary-order-value/visual.json:1-578`.
  - `definition/pages/growth/visuals/growth-change/visual.json:1-594`, `definition/pages/growth/visuals/growth-country-card/visual.json:1-577`, `definition/pages/growth/visuals/growth-category/visual.json:1-577`, `definition/pages/growth/visuals/growth-products/visual.json:1-591`.
  - `definition/pages/summary/visuals/summary-subtitle/visual.json:1-252`, `definition/pages/summary/visuals/summary-subtitle-order/visual.json:1-252`, `definition/pages/growth/visuals/growth-subtitle/visual.json:1-252`, `definition/pages/growth/visuals/growth-subtitle-loss/visual.json:1-247`.
- Why: Q1 and Q2. The report files supply no authored description of what these comparisons show. The live announcements and any available data alternative still need checking.
- Fix: Add descriptions that explain the comparison and where relevant its period or scope. Verify what the service announces after filters change. Source: `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/review-report/references/accessibility-audit.md:40-49`.

### MINOR C. Colour and accessibility | Summary and Growth > Header callouts

- Location: Summary visual IDs `summary-subtitle` and `summary-subtitle-order`, Growth visual IDs `growth-subtitle` and `growth-subtitle-loss`.
- Issue: The four callout cards are excluded from the saved Tab sequence. They carry measure values about the results.
- Evidence: PBIR metadata, `definition/pages/summary/visuals/summary-subtitle/visual.json:225-250`, `definition/pages/summary/visuals/summary-subtitle-order/visual.json:225-250`, `definition/pages/growth/visuals/growth-subtitle/visual.json:230-250`, and `definition/pages/growth/visuals/growth-subtitle-loss/visual.json:225-245`. The four files bind the respective callout measures and store `tabOrder: -1`. The charts and cards show related results on both screenshots.
- Why: Q1 and Q2. A keyboard reader may need to assemble the takeaway from separate visuals. This is a saved focus setting. The actual reading path still needs a live test.
- Fix: Give the callouts a position in the reading order or expose the same information in a focusable equivalent. Verify the result with keyboard and screen reader. Source: `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/review-report/references/accessibility-audit.md:23-49`.

## Needs a look

- **D and E. Filters, comparison dates and navigation.** In the release candidate start in Summary (saved at `definition/pages/pages.json:3-7`). Check 2012 and United States separately, then try 2011 and return to the default. Confirm the Growth data and dates, the message when prior coverage is missing, what Summary history retains, and which figures change on chart clicks. Navigate both ways and reset with a representative viewer. The sync groups are saved in `definition/pages/summary/visuals/p1-year-slicer/visual.json:263`, `definition/pages/summary/visuals/p1-country-slicer/visual.json:222`, `definition/pages/growth/visuals/growth-year-slicer/visual.json:263` and `definition/pages/growth/visuals/growth-country-slicer/visual.json:222`. Source: R49.
- **C. Keyboard and screen reader.** Check Tab, Shift+Tab, announcements, and access to chart values and callouts on both pages in the service. The two Growth charts share `tabOrder: 5000` (`definition/pages/growth/visuals/growth-waterfall/visual.json:10` and `definition/pages/growth/visuals/growth-movers/visual.json:10`). If the sparkline design is retained, test access to equivalent trends. The four Summary area charts store `tabOrder: -1` and have alt text in `definition/pages/summary/visuals/summary-sales-spark/visual.json:10,324`, `definition/pages/summary/visuals/summary-orders-spark/visual.json:10,324`, `definition/pages/summary/visuals/summary-buyers-spark/visual.json:10,324`, and `definition/pages/summary/visuals/summary-order-value-spark/visual.json:10,324`. Source: `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/review-report/references/accessibility-audit.md:23-49`.
- **D. Current callout values.** Rerun the model query against the release model for 2013 All, then for the approved 2012 and United States test choices (`docs/report-build/41_final_pass_changes.md:31-34`). Compare the callouts, card values, country and category shares and product rankings with the rendered values. The saved samples cover the checks in Overall assessment. The live text is defined in `fabric/sm_dwh_sales.SemanticModel/definition/tables/Sales.tmdl:548-592`. Source: `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/pbi-report-design/references/quality-gate.md:35-41`.
- **A and B. Release layout.** Match the published revision to the reviewed files and capture both full pages at the agreed viewing size. Inspect Growth labels with the longest product names, the basket bar widths and label contrast, and the Summary card treatment once its scope is confirmed. The files set 1120 × 696 for both pages (`definition/pages/summary/page.json:3-7`, `definition/pages/growth/page.json:3-7)). Capture native portrait views if phone use is in scope. Source: `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/pbi-report-design/references/quality-gate.md:7-9,43-48`.

## Ask the business

- **D. Summary.** What would the sales manager call healthy growth when sales rise and order value falls? Confirm whether the report should give a target or leave the trade-off visible for the manager to judge. See `docs/report-build/34_two_page_plan.md:8-12`. Source: R28 and R30.
- **B and E. Summary.** Confirm with the report owner whether the monthly and basket charts should retain all years and whether the four sparklines should still be published. The fixed history and retained sparkline definitions in PBIR need to be reconciled with `docs/report-build/41_final_pass_changes.md:16-20`, `docs/report-build/35_html_v2_brief_2page.md:12-17`, and the earlier requirements in `docs/report-build/30_build5_brief.md:23-29`. This determines the scope labels and which card trends need release testing. Source: R39 and R50.
- **C and E. Both pages.** Confirm the release viewer role, desktop viewing size and whether phone use is in scope. `PLAN.md:4-9` describes the showcase goal and leaves report access and device needs open. Source: R49 and R50.

## Next actions

1. Make the Growth comparison dates follow Year. Check the 2013 default, the 2012 comparison and a year without a valid baseline.
2. Give the three clipped Top movers labels room and verify all six names at the release viewing size. Check the retained chart and card settings against the confirmed Summary scope.
3. Resolve the minor findings, rerun the live data and accessibility checks, and capture both release pages at the agreed size.
