# Build 4 brief: new layout, cards with change value, button and matrix polish

Process: `docs/report-build/20_layer-build-plan.md`. Record: `docs/report-build/layers/B4_layout-cards.json`. Report: `fabric/rpt_sales_review.Report`. Decisions: `docs/report-build/28_decisions_log.md` (6 and 8). Look first at: current report `docs/proofs/layers/B3_polish/pbi/default_canvas.png`, target `docs/proofs/layers/B2_cards-and-charts/html_page1.png`, and the card test `docs/report-build/card_spike2/pbi/default_canvas.png` (cards at the top left show the working change value).

Real project practice (Saidev, 2026-12-07): build and review as a real project would. Where the course simplifies, say so in the handoff.

## New layout (decided by Saidev and Claude: the old text box was too big)

Canvas 1280 x 720. Title bar (0 to 52) and filters stay. Do not touch the slicers, the Growth and Customers buttons or the title items.

| Visual | x | y | w | h |
|---|---|---|---|---|
| 4 KPI cards | 16, 331, 646, 961 | 62 | 303 | 104 |
| `p1-sales-by-month-and-year` (matrix) | 16 | 176 | 520 | 384 |
| `p1-basket-orders-by-year-and-basket-type` (chart) | 552 | 176 | 712 | 384 |
| 4 text columns | 16, 332, 648, 964 | 570 | 300 | 134 |

## What to build

1. Cards (`p1-sales-card`, `p1-orders-card`, `p1-buyers-card`, `p1-sales-per-order-card`), 303 x 104, one border (1 px `#d9d9dd`, radius 8), white fill. Content, top to bottom: value (about 28 px bold, `#17171c`), label below it (12 px, muted `#75758a`, "Sales 2013" etc.), then the change line from a reference label in green `#0f7a5c` (red `#d94f30` for Sales per Order), 11 px. The change value form is PROVEN: copy it from the test card `docs/report-build/card_spike2/rpt_card_spike2.Report/definition/pages/summary/visuals/spike-e/visual.json` (selectors with `metadata`, `id: field-<uuid>` and `order` on every referenceLabel entry; each card needs its own new UUID and its own main-measure query reference). Fix what the test showed: the label was clipped at the top, and a divider line appeared under the value (turn the divider off), with enough padding. Reference label measure per card: Sales: `Sales YoY %` (format `+0.0%;-0.0%;0.0%`, title "vs 2012"). Orders: `Orders YoY %`, same. Buyers and Sales per Order have no YoY measure in the model and the model must not change: use the measure `Buyers Prior Year` and `Sales per Order Prior Year`, number format `#,##0`, title "vs 2012" (so the line reads "vs 2012 3,255"). The trend line is parked: do not build it, do not use the `kpi` visual. Keep each card's visual filter `Date[Year]` = 2013.
2. `p1-nav-summary`: set the action to NONE (no page navigation). Power BI greys out a button that points to its own page. Keep it dark: fill `#17171c`, text `#ffffff`, outline `#17171c`, same size.
3. Matrix: new box above. Cell gradient on Sales: lowest `#f1f5ff` (was `#e8edff`), highest `#4c6ee6`. Text 10 pt (values) and 10 pt bold (headers and totals). Make the four columns (2011, 2012, 2013, Total) fill the 520 px width, with the Month Name column about 100 px. Keep full numbers, the totals, the title "Sales by Month and Year".
4. Chart: new box above. Everything else stays as built in build 3.
5. Text strip: repurpose `p1-what-changed` as column 1, and create `p1-what-changed-2`, `-3` and `-4` as columns 2 to 4 (same look: white fill, 1 px `#d9d9dd` outline, radius 8, 12 px padding, heading 14 px bold `#17171c`, body 14 px `#75758a`). Column text (exact):
   - 1: "2012: cheaper bike models." / "The lowest bike price went from 2,049 to 540. Orders rose 48% while sales fell 17%."
   - 2: "End of 2012: add-ons." / "Accessories and clothing first sold on 2012-12-28."
   - 3: "2013: add-on only orders." / "11,581 add-on only orders, at about 51 each. 88% of 2013 bike orders also held an add-on."
   - 4: "Sales per order fell" / "from 1,787 to 768 because of these two changes. No product got cheaper from one year to the next."
   Text must fit without clipping in 300 x 134. If 14 px does not fit in column 4, use 13 px for all four and say so. Alt text on each. Give each new visual a new unique 20 hex character name folder as in the other visuals.

## Rules

1. Follow the Microsoft `powerbi-report-cli` skill and read every rule quoted in the record. Use the Data Goblin guides named there. Do not use the `pbir` CLI.
2. Run each lookup in the record exactly as written, with `--out docs/report-build/layers/<out>`. Do not edit the outputs.
3. Change only the files in `allowed_paths`. Do not delete any visual folder. Do not change the record's rules, allowed paths or lookup commands. Do not change the model.
4. Validate with `powerbi-report-author validate fabric/rpt_sales_review.Report`. Fix errors in your files. Do not add exceptions or edit `validator_exceptions.json`. Then write the sha256 of every changed or new file into `validation.file_hashes` (path relative to the report folder). Write nothing to the report after that.
5. Do NOT run the layer check script. Claude runs it.
6. Never run bare `python` or `node`. Write script files and run them by path. Do not commit.
7. Handoff: `docs/report-build/layers/B4_layout-cards/HANDOFF.md`: for each numbered item above, done or not done, and how; the validator's last line.
