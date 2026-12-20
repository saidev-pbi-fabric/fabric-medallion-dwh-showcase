# Sales Review: design review (PBIR, TMDL, screenshots and Build 5 brief)

Stage: pre-deployment (published to the dev workspace).

## Overall assessment

Overall: Summary shows the year-over-year KPIs and Growth shows the drivers, but the default view omits the four required KPI sparklines and cuts off the names of the three biggest gainers. Final release assessment needs a matching published revision, representative filter and keyboard tests, and data results for the callouts.

0 critical, 2 major, 3 minor.

- Evidence: `summary.png` is attachment 1 (Summary, `step4/try2/default.png`) and `growth.png` is attachment 2 (Growth, `step4/growth/default.png`). Both show signed-in Edge on 2026-12-15 at 1175 × 700, with the report at 80%, Year 2013 and Country All. The attachment names below identify the supplied evidence.
- Scope: Report-relative paths start at `fabric/rpt_sales_review.Report/`. The local PBIR and captures agree on the visible layout and chart titles. No published definition or revision ID was supplied. TMDL citations refer to the supplied local model.
- Requirements: `docs/report-build/30_build5_brief.md:23-30` documents the card, trend and basket-chart work. Its 1280 × 720 layout and matrix describe an earlier design than the 1120 × 696 PBIR with a monthly line chart. The review uses the brief's explicit sparkline requirement and leaves the rest of the layout acceptance criteria for confirmation.
- Layout and chart fit: Both captures repeat the same header, filters and four-card row. Card gaps and chart gaps are consistent within their rows. The monthly line chart fits the time comparison, the three-part stack fits basket mix, and the Growth charts show country contributions and product changes.

## Critical

None verified within the reviewed scope.

## Major

**MAJOR B. Layout and hierarchy | Summary > KPI sparklines**  
Location: Summary, visual IDs and PBIR files:

- `summary-sales-spark` in `definition/pages/summary/visuals/summary-sales-spark/visual.json:3-13`
- `summary-orders-spark` in `definition/pages/summary/visuals/summary-orders-spark/visual.json:3-13`
- `summary-buyers-spark` in `definition/pages/summary/visuals/summary-buyers-spark/visual.json:3-13`
- `summary-order-value-spark` in `definition/pages/summary/visuals/summary-order-value-spark/visual.json:3-13`

Issue: The four KPI sparklines are absent from the default dev view.  
Evidence: Screenshot, `summary.png`, right sides of the Sales, Orders, Buyers and Sales per Order cards. All four trend areas are blank. PBIR metadata, positions and area chart types at the four locations above. Requirement text, `docs/report-build/30_build5_brief.md:25-27`, calls for a 36-month trend beside each KPI.  
Why: Readers can see each KPI's year-over-year change. Only Sales has a monthly trend elsewhere on the page, so readers lose the required monthly context for the other three KPIs.  
Fix: Match the deployed revision to the PBIR and trace the blank area charts in the dev workspace. Restore the four existing trends beside their cards and capture the default view and a changed Year selection to confirm all four display and retain the intended history. Source: R19.

**MAJOR A. Visual selection | Growth > Top movers (`growth-movers`)**  
Location: `definition/pages/growth/visuals/growth-movers/visual.json:3`, Growth, visual ID `growth-movers`.  
Issue: The three gainers' product names are truncated.  
Evidence: Screenshot, `growth.png`, first three labels in the right chart. Two rows show the same “Mountain-200 Black...” label and the other shows “Mountain-200 Silver...”. PBIR metadata, same file at lines 15-29, binds Product Name to the category.  
Why: Readers can rank the bar values but must take another step to identify the exact products and distinguish the two Black variants.  
Fix: Give the existing category labels more horizontal space or use unique shorter labels that preserve the variant or size. Keep the ranked bars if all six names can be distinguished at the captured width. A ranked table is a fallback if the full identifiers need more room. Source: `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/review-report/references/best-practices.md:66`.

## Minor

**MINOR C. Colour and accessibility | Summary > Basket orders by year (`summary-basket`)**  
Location: `definition/pages/summary/visuals/summary-basket/visual.json:3`, Summary, visual ID `summary-basket`.  
Issue: White percentage labels on the light grey Bike only segments fall below the 4.5:1 design threshold for small text.  
Evidence: Screenshot, `summary.png`, right chart, the 2011 “100%” label. The label core and adjacent fill sample as `#FFFFFF` and `#8A94A6`, a 3.06:1 contrast ratio. The same pairing is visible on the 2012 “98%” and 2013 “6%” segments. PBIR metadata, same file at lines 254-280 and 386-411, records the label size and colours.  
Why: The segment sizes still convey the broad mix, but the exact percentages are harder to read in the captured view.  
Fix: Use dark text for labels on the light grey segment if the native visual supports a series-level label override. Otherwise darken the fill while keeping it distinct from the other series. Recheck the rendered label and fill pairs. Source: `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/pbi-report-design/references/visual-colors.md:41`.

**MINOR C. Colour and accessibility | Summary > Sales by month (`summary-monthly`)**  
Location: `definition/pages/summary/visuals/summary-monthly/visual.json:3`, Summary, visual ID `summary-monthly`.  
Issue: The two historical lines use the same marker shape and line treatment and are identified by colour.  
Evidence: Screenshot, `summary.png`, left chart and legend. The 2011 and 2012 lines both use solid strokes and circles and run close together around January, February and December. PBIR metadata, same file at lines 250-303 and 431-456, applies series colours and a shared circle marker.  
Why: Readers can follow the highlighted 2013 trend, but comparing the two historical years takes extra effort when their marks are close.  
Fix: Add a second cue for the historical series, such as distinct marker shapes or line styles, and check that the legend makes the cue usable. Source: `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/pbi-report-design/references/visual-colors.md:194`.

**MINOR D. Data storytelling | Growth > Sales change by country (`growth-waterfall`)**  
Location: `definition/pages/growth/visuals/growth-waterfall/visual.json:3`, Growth, visual ID `growth-waterfall`.  
Issue: The chart includes an unexplained “n/a” category with a positive contribution.  
Evidence: Screenshot, `growth.png`, left chart, between Germany and United Kingdom. PBIR metadata, same file at lines 17-29, binds Customer Country. TMDL, `fabric/sm_dwh_sales.SemanticModel/definition/tables/Customer.tmdl:59-60`, defines the label as missing country in the source.  
Why: Readers can still see the country changes and total, but have to infer what the unassigned contribution means.  
Fix: Label this bucket “Unknown country” and preserve its contribution to the total. Source: `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/review-report/references/best-practices.md:66`.

## Needs a look

- **D. Comparison period on Growth.** PBIR metadata: `growth-waterfall` in `definition/pages/growth/visuals/growth-waterfall/visual.json:164` and `growth-movers` in `definition/pages/growth/visuals/growth-movers/visual.json:209` hard-code 2012 to 2013, while `growth-year-slicer` in `definition/pages/growth/visuals/growth-year-slicer/visual.json:310-329` lists other years. TMDL: `fabric/sm_dwh_sales.SemanticModel/definition/tables/Sales.tmdl:449-476` defines changes from the active period and its prior year. The captures only cover 2013, when the captions agree with the selected year. Select 2012 and 2011 in dev and verify that the marks and captions agree, including how the charts present a year with no prior comparison. Source: `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/pbi-report-design/references/page-titles.md:87`.
- **E. Year and Country filter scope on Summary and Growth.** PBIR metadata: `p1-year-slicer` and `p1-country-slicer` in `definition/pages/summary/visuals/p1-year-slicer/visual.json:263` and `definition/pages/summary/visuals/p1-country-slicer/visual.json:222` have sync groups also present in `growth-year-slicer` and `growth-country-slicer`. Summary's `definition/pages/summary/page.json:510-512` explicitly exempts `summary-basket` from Year filtering, and TMDL at `fabric/sm_dwh_sales.SemanticModel/definition/tables/Sales.tmdl:524-535` fixes the `summary-monthly` series to three years. The four sparkline IDs listed above have outgoing interaction overrides. Test Year and Country separately, sample a chart click, switch pages through both navigation routes, and reset as a representative viewer. Check which visuals retain history, whether sparkline clicks leave other visuals stable, and whether the pages keep the expected filter state. Source: R49.
- **C. Keyboard and screen reader on Summary and Growth.** PBIR metadata: each of the four Summary sparkline files has `tabOrder: -1` at line 10 and an alt-text property at line 324. The main charts `summary-monthly`, `summary-basket`, `growth-waterfall` and `growth-movers` have no explicit alt text in their respective `definition/pages/<page>/visuals/<visual id>/visual.json` files (searched lines 1-460, 1-576, 1-305 and 1-433). The Growth charts both store tab order 5000 at line 10 of those files. Verify actual Tab and Shift+Tab traversal and announcements for the headings, controls, cards and charts. Confirm that keyboard and screen-reader users can get the KPI trend information or an equivalent. Source: `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/review-report/references/accessibility-audit.md:23`.
- **D. Callout values and rankings on Summary and Growth.** Screenshot and TMDL: the default figures are visible in `summary.png` and `growth.png`, and the measures behind `summary-subtitle`, `summary-subtitle-order`, `growth-subtitle` and `growth-subtitle-loss` are defined at `fabric/sm_dwh_sales.SemanticModel/definition/tables/Sales.tmdl:548-592`. The captures and model definitions identify the assertions. A same-context result export is needed to verify the percentages, country and category contributions and the top decliner independently. Include one non-default country and one year with limited prior data. Source: `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/pbi-report-design/references/quality-gate.md:35`.
- **B. Release layout on Summary and Growth.** Screenshot and PBIR metadata: at the bottom of each capture, the Power BI footer covers the canvas edge. Compare the dev publication to the local `definition/pages/summary/page.json:4-7` and `definition/pages/growth/page.json:4-7` with a full-canvas capture at the intended viewing size. Recheck the basket column width and any accepted Build 5 layout requirements against that revision. If phone use is confirmed, obtain a native portrait capture. The supplied PBIR inventory has no per-visual mobile placements.

## Ask the business

- **D. Audience and decisions, Summary and Growth.** `PLAN.md:4-9` describes a learning and proof-of-work project. Confirm the intended report reader, the decisions each page should support, and any comparisons that must be available without hover. The brief specifies visual work and leaves these decisions open. Source: R27 and R28.
- **B and E. Release acceptance, Summary and Growth.** Confirm the approved layout revision, expected devices and viewer roles, and which charts should follow Year and Country. The Build 5 dimensions, matrix and text strip in `docs/report-build/30_build5_brief.md:13-30` need confirmation against the current dev design. This determines the layout, mobile and interaction checks needed for sign-off. Source: R49 and R50.

## Next actions

1. Match the dev report to the reviewed PBIR, restore the four KPI trends, and confirm that each appears beside its card in the default Summary view.
2. Make all six Growth product names distinguishable without hover. Fix the basket label contrast, differentiate the historical lines, and label the unknown country bucket.
3. Run the filter, navigation and accessibility checks with a representative viewer, compare callouts to same-context results, and capture both full pages at the agreed viewing size.

## Test notes

- Loaded from `~/.claude/skills/powerbi-design-review/`: `SKILL.md`, `references/review-procedure.md`, `references/checks-by-category.md`, `references/severity-rubric.md` and `references/output-template.md`.
- Loaded `~/.claude/references/pbi-visual-rules.md` and applied `~/.claude/skills/humanizer/SKILL.md` to the prose.
- The newest installed reports plugin with a `skills/` directory resolved to `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/`. Consulted `pbi-report-design/references/` files `chart-selection.md`, `anti-patterns.md`, `layout-guidelines.md`, `design-identity.md`, `page-shapes.md`, `visual-colors.md`, `quality-gate.md`, `mobile.md`, `page-titles.md` and `tooltips-and-annotations.md`. Consulted `review-report/references/` files `accessibility-audit.md`, `best-practices.md` and `performance-audit.md`. All named sources for the applied checks resolved.
- Instruction ambiguity at `powerbi-design-review/SKILL.md:9,15,27`: the review needs no renderer or tenant login, but the pre-deployment gate refers to fresh rendering and a model query (Kurt's `pbi-report-design/references/quality-gate.md:9,39`). Used the supplied captures and recorded the remaining live and result checks. The same reference uses different severity labels at lines 55 and 59, so this review applied the local rubric and template required at `powerbi-design-review/SKILL.md:18-19`.
- Instruction ambiguity at `powerbi-design-review/SKILL.md:15-16`: the linked procedure and check sources vary between strict equal gaps across rows and separate spacing tiers. Applied the local procedure's tiered comparison. At `powerbi-design-review/SKILL.md:26`, directory-glob syntax is tool-dependent. Enumerated the version directories with a `skills` child and sorted by numeric version.
- Verified findings: **Critical 0, Major 2, Minor 3.** Pending checks and questions carry no severity.
