# Build 5 brief: sparklines beside the cards, card height, narrower bars

Process: `docs/report-build/20_layer-build-plan.md`. Record: `docs/report-build/layers/B5_sparklines.json`. Report: `fabric/rpt_sales_review.Report`. Decisions: `docs/report-build/28_decisions_log.md`. Look first at: the current report `docs/proofs/layers/B4_layout-cards/pbi/default_canvas.png` and the target `docs/proofs/layers/B4_layout-cards/html_page1.png` (the HTML cards have a big number on the left and a small trend line on the right).

Real project practice (Saidev, 2026-12-07): build and review as a real project would. Where the course simplifies, say so in the handoff.

## Why

1. The new card has no native trend line (Tabular Editor KPI guide, 2026; our own tests). The native route is a small separate chart beside the card, with all its chrome removed, so that card and chart read as one visual.
2. In the current render the labels under the values (Sales 2013 ...) are cut off at the bottom: the card is too short for value, label and change line.
3. The 100% stacked columns look far too wide. The report does not have to copy the HTML's proportions: a smaller, calmer look is better.

## New geometry (canvas 1280 x 720)

| Visual | x | y | w | h |
|---|---|---|---|---|
| 4 KPI cards | 16, 331, 646, 961 | 62 | 303 | 116 |
| 4 sparklines (`p1-sales-spark`, `p1-orders-spark`, `p1-buyers-spark`, `p1-sales-per-order-spark`) | card x + 176 | 72 | 116 | 52 |
| `p1-sales-by-month-and-year` (matrix) | 16 | 188 | 520 | 380 |
| `p1-basket-orders-by-year-and-basket-type` (chart) | 552 | 188 | 712 | 380 |
| 4 text columns | 16, 332, 648, 964 | 578 | 300 | 126 |

## What to build

1. **Cards (4):** new height 116. The value (about 28 px bold) stays top left, the label under it, the change line under that. Make sure the label is fully visible: if it still clips, lower the value to 26 px, reduce the padding between the three lines, or set the label to 11 px. The sparkline sits to the right (x + 176 to x + 292), so keep value, label and change line inside the left 165 px. Do not change the measures, filters or change-line setup.
2. **Sparklines (4 new visuals, `areaChart`):** axis `Date[Month Start]`, value = Sales, Orders, Buyers, Sales per Order respectively. All 36 months (no year filter on these). Remove everything except the line and a soft fill: no axes (category and value axis hidden), no gridlines, no legend, no title, no data labels, no markers, no border, transparent background, no visual header icons, zero padding. Line 2 px `#4c6ee6` with an area fill of the same colour at about 85% transparency. The Sales per Order sparkline uses `#d94f30` (its change is negative). Value axis must not start at zero for a trend (let it auto-scale). Alt text "Trend of <measure> by month". `tabOrder` after its card.
   The sparklines must not cross-filter the other visuals: in `definition/pages/summary/page.json` add visual interactions from each sparkline to every other visual with type `NoFilter` (PBIR `visualInteractions`; check the schema and the page guides). If the validator rejects it, say so in the handoff and do not invent a form.
3. **Matrix, chart:** new boxes above.
4. **Chart bars:** make the columns clearly narrower: set the space between categories (`categoryAxis.innerPadding`, see `cartesian-part-02.md` "layout" and "categoryAxis") so each column is about 40% of its slot, and keep the labels, colours and 0 to 100% axis. If the columns are still wider than 140 px at 712 px, raise the padding further.
5. **Text strip:** new y 578, height 126, body and heading 13 px (not 14) so all four texts fit without clipping. Same text and look as now.

## Rules

1. Follow the Microsoft `powerbi-report-cli` skill and read every rule quoted in the record. Use the Data Goblin guides named there. Do not use the `pbir` CLI.
2. Run each lookup in the record exactly as written, with `--out docs/report-build/layers/<out>`. Do not edit the outputs.
3. Change only the files in `allowed_paths`. Do not delete any visual folder. Do not change the record's rules, allowed paths or lookup commands. Do not change the model, the slicers, the buttons or the title items.
4. Validate with `powerbi-report-author validate fabric/rpt_sales_review.Report`. Fix errors in your files. Do not add exceptions or edit `validator_exceptions.json`. Then write the sha256 of every changed or new file into `validation.file_hashes` (path relative to the report folder). Write nothing to the report after that.
5. Do NOT run the layer check script. Claude runs it.
6. Never run bare `python` or `node`. Write script files and run them by path. Do not commit.
7. New visuals get new unique 20 hex character folder names like the other visuals use, but use the readable names above for the folder and the `name` field, as the existing visuals do.
8. Handoff: `docs/report-build/layers/B5_sparklines/HANDOFF.md`: for each numbered item above, done or not done, and how; the validator's last line.
