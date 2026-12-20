# Build 2 brief: three KPI cards and three visuals (Summary page)

Process: `docs/report-build/20_layer-build-plan.md` ("Three builds"). Record: `docs/report-build/layers/B2_cards-and-charts.json`. Report: `fabric/rpt_sales_review.Report`. Target picture: `docs/mockups/sales_review_mockup.html`, page 1 (open it in Edge to see the target). Spec: `docs/report-build/contract/report_spec.json`, page 1 entries named below. Model: `fabric/sm_dwh_sales.SemanticModel/definition/` (use only tables, columns and measures that exist there; the report binding in `definition.pbir` is already set, do not change it).

Real project practice (Saidev, 2026-12-07): build and review as a real project would. Where the course simplifies, say so in the handoff.

Goal: the page matches the HTML to about 80%. The card change value and the card trend line are PARKED (a separate test is finding a working form): do not build them and do not fake them with typed text. Everything else below must be visible on the rendered page.

## Build these six visuals (and nothing else)

Look for all six: white fill, 1 px outline `#d9d9dd`, corner radius 8, Segoe UI. Muted text `#75758a`, main text `#17171c`. Do not add a second border or a drop shadow. Do not use display units (no "16M" or "21K"): show full numbers.

1. `p1-orders-card` (x 331, y 62, w 303, h 88): card with measure Orders, visual filter `Date[Year]` = 2013. Label "Orders 2013" (9 px, muted). Value 21,287 (about 20 px, main text).
2. `p1-buyers-card` (x 646, y 62, w 303, h 88): same pattern. Measure Buyers. Label "Buyers 2013". Value 17,427.
3. `p1-sales-per-order-card` (x 961, y 62, w 303, h 88): same pattern. Measure Sales per Order. Label "Sales per Order 2013". Value 768.
   Copy the working form of `p1-sales-card` (already built; read its `visual.json`) so the four cards look the same. Keep each card at the pattern: one border, label above value, left aligned, 8 px inner padding.
4. `p1-sales-by-month-and-year` (x 16, y 160, w 410, h 544): matrix. Rows `Date[Month Name]` in calendar order (January to December). Columns `Date[Year]`. Values Sales (full numbers, no abbreviation). Visual filter `Date[Year]` 2011 to 2013 (36 full months). Cell background gradient on Sales, low `#f1f5ff` to high `#4c6ee6`. Visual title "Sales by Month and Year" (12 px, bold, main text). Show row and column totals if the HTML shows them; the Total column must not clip. Tooltip: add the measure Orders to the tooltip. Expected examples: April 2011 sales 502,042 (157 orders), June 2011 737,793.
5. `p1-basket-orders-by-year-and-basket-type` (x 436, y 160, w 420, h 544): 100% stacked column chart (`hundredPercentStackedColumnChart`). Axis `Date[Year]` (2011 to 2013 visual filter), legend `Basket Type[Basket Type]`, values Basket Orders. Series colours: Bike only `#17171c`, Bike + add-on `#4c6ee6`, Add-on only `#d94f30`. Data labels on, value axis 0% to 100%. Legend at the top. Visual title "Basket Orders by Year and Basket Type (100%)". Expected: 2013 Bike only 1,205, Bike + add-on 8,501, Add-on only 11,581; 2012 Bike only 3,207, Bike + add-on 62; 2011 Bike only 2,216.
6. `p1-what-changed` (x 866, y 160, w 398, h 544): static text box with a white fill, 1 px outline `#d9d9dd`, radius 8, 16 px inner padding. Title line "What changed" (14 px, bold). Then four blocks, each with a bold heading (12 px, main text) and body text (12 px, muted `#75758a`):
   - "2012: cheaper bike models." / "The lowest bike price went from 2,049 to 540. Orders rose 48% while sales fell 17%."
   - "End of 2012: add-ons." / "Accessories and clothing first sold on 2012-12-28."
   - "2013: add-on only orders." / "11,581 add-on only orders, at about 51 each. 88% of 2013 bike orders also held an add-on."
   - "Sales per order fell" / "from 1,787 to 768 because of these two changes. No product got cheaper from one year to the next."
   All text must fit without clipping. Static text, no fields.

## Rules

1. Follow the Microsoft `powerbi-report-cli` skill (`~/.claude/skills-for-fabric/plugins/powerbi-authoring/skills/powerbi-report-cli`) and read every rule quoted in the record. Use the Data Goblin guides named there for design. Do not use the `pbir` CLI.
2. Run each lookup in the record exactly as written, with `--out docs/report-build/layers/<out>`. Do not edit the outputs.
3. Change only the files in `allowed_paths`. Do not change the record's rules, allowed paths or lookup commands. Do not change the slicers, the buttons, the title items or the Sales card.
4. Validate with `powerbi-report-author validate fabric/rpt_sales_review.Report`. Fix errors in your files. Do not add exceptions or edit `validator_exceptions.json`. If a rule cannot pass, say which one in the handoff. Then write the sha256 of every changed file into `validation.file_hashes` (path relative to the report folder). Write nothing to the report after that.
5. Do NOT run the layer check script. Claude runs it.
6. Never run bare `python` or `node`. Write script files and run them by path. Do not commit.
7. Handoff: `docs/report-build/layers/B2_cards-and-charts/HANDOFF.md`: one line per visual with final x, y, w, h and look, every gap, the validator's last line.
