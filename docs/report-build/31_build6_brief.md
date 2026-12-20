# Build 6 brief: safe polish after the cold design reviews

Process: `docs/report-build/20_layer-build-plan.md`. Record: `docs/report-build/layers/B6_polish2.json`. Report: `fabric/rpt_sales_review.Report`. Read first: the lessons log `docs/report-build/lessons/LESSONS.md` (quick rules, L03, L06, L21, L22), the cold reviews `docs/report-build/reviews/cold_review_powerbi_B5.md` and `cold_review_html_mockup.md`, and the current render `docs/proofs/layers/B5_sparklines/pbi/default_canvas.png`.

Real project practice (Saidev, 2026-12-07): build and review as a real project would. Where the course simplifies, say so in the handoff.

All items are style or wording fixes. Do not change measures, the model, the matrix, the cards or the text strip. The bigger redesign (matrix replaced by a line chart, callouts, new measures) waits for Saidev's decision: do not start it.

## What to do

1. **Sparklines (4 visuals):** the line drops sharply at the right end because the date axis runs past 2013 into empty months. Add the same visual filter as the other visuals: `Date[Year]` 2011 to 2013 (36 full months). Nothing else changes on them.
2. **Chart colours with meaning** (`p1-basket-orders-by-year-and-basket-type`): the old black, red and blue carry no meaning, and red reads as "bad". New series colours by name: Bike only `#4c6ee6` (blue, unchanged), Bike + add-on `#99adf2` (light blue), Add-on only `#75758a` (grey). Data label colour: white on the blue, dark `#17171c` on the light blue and white on the grey, so every label stays readable. Keep everything else. Red stays only for a bad change on a card.
3. **Headline title** (`p1-title`): replace "Summary" with the finding "2013 sales up 180%, but each order is worth less" (same look: 19 px semibold `#17171c`, one line, must end before x 630). `p1-subtitle` text becomes: "Sales, orders, buyers and sales per order, 2011 to 2013. The cards compare 2013 with 2012." (12 px, muted `#75758a`, one line, ends before x 630). Both stay at their positions.
4. **Labelled filters:** the two dropdowns have no label. New geometry in the header bar (all y 8, height 36 for the slicers): `p1-year-label` textbox "Year" at x 930, y 15, w 34, h 22; `p1-year-slicer` x 968, w 110; `p1-country-label` textbox "Country" at x 1088, y 15, w 52, h 22; `p1-country-slicer` x 1144, w 118. The labels are 12 px, muted `#75758a`, right aligned, no background, border, or padding that moves the text. Alt text on each. Keep the slicers' header hidden and padding 0, their look and their page-only setting. Do not touch `validator_exceptions.json`.

## Rules

1. Follow the Microsoft `powerbi-report-cli` skill and read every rule quoted in the record. Use the Data Goblin guides named there. Do not use the `pbir` CLI.
2. Run each lookup in the record exactly as written, with `--out docs/report-build/layers/<out>`. Do not edit the outputs.
3. Change only the files in `allowed_paths`. Do not delete any visual folder. Do not change the record's rules, allowed paths or lookup commands. Do not change the model.
4. Validate with `powerbi-report-author validate fabric/rpt_sales_review.Report`. Fix errors in your files. Do not add exceptions. Then write the sha256 of every changed or new file into `validation.file_hashes` (path relative to the report folder). Write nothing to the report after that.
5. Do NOT run the layer check script. Claude runs it.
6. Never run bare `python` or `node`. Write script files and run them by path. Do not commit.
7. New visuals get a readable folder and `name` like the existing ones.
8. Handoff: `docs/report-build/layers/B6_polish2/HANDOFF.md`: for each numbered item, done or not done and how; the validator's last line.
