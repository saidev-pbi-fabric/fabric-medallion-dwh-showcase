# Build 3 brief: polish of page 1 (style fixes only)

Process: `docs/report-build/20_layer-build-plan.md` ("Three builds"). Record: `docs/report-build/layers/B3_polish.json`. Report: `fabric/rpt_sales_review.Report`. Pictures to compare: the Power BI page `docs/proofs/layers/B2_cards-and-charts/pbi/default_canvas.png` and the target `docs/proofs/layers/B2_cards-and-charts/html_page1.png` (open both and look at them first). Mock-up: `docs/mockups/sales_review_mockup.html`.

Real project practice (Saidev, 2026-12-07): build and review as a real project would. Where the course simplifies, say so in the handoff.

All changes below are style fixes: no new visual, no change of fields, measures or filters. The card change value and card trend line stay PARKED: do not build them. Do not touch the slicers, the other buttons or the title items.

## Gaps to fix, by visual

1. `p1-nav-summary`: renders mid-grey, it must be dark (fill `#17171c`, text `#ffffff`, outline `#17171c`). Power BI treats a page-navigation button pointing to its own page as disabled. Style the disabled state to match the default dark state, using the state selectors in `button-part-02.md` (Dual-Entry Pattern and State Selectors).
2. The four cards (`p1-sales-card`, `p1-orders-card`, `p1-buyers-card`, `p1-sales-per-order-card`): in the HTML the value is big and bold at the top left (about 28 px, bold, `#17171c`), and the label sits BELOW the value (12 px, muted `#75758a`). Now the label is above a small value. Move the label below the value, make the value about 28 px bold, left aligned with about 16 px left padding. Keep one 1 px `#d9d9dd` border, radius 8, white fill, size 303 x 88. All four must be identical in look. Make `p1-sales-card` right first, then copy the form to the other three, changing only the measure, the label text and the filter.
3. `p1-sales-by-month-and-year` (matrix): (a) remove the grey row stripes (banding off); (b) add a cell background gradient on the Sales values: lowest `#e8edff`, highest `#4c6ee6`, from the lowest to the highest Sales value in the visible cells; (c) header row bold 12 px with a dark bottom line, no vertical lines, row and column totals bold; (d) values font 12 px; (e) text colour auto or white on the darker cells if the guide supports it. The Total column and the Total row must stay visible and not clip. Keep full numbers.
4. `p1-basket-orders-by-year-and-basket-type` (100% stacked column): series colours by name: Bike only `#4c6ee6`, Bike + add-on `#d94f30`, Add-on only `#17171c`. Hide both axis titles ("Basket Orders" and "Year"). Hide the legend title ("Basket Type") but keep the legend at the top. Data labels white, bold, 11 px. Keep the value axis 0% to 100% and the title "Basket Orders by Year and Basket Type (100%)".
5. `p1-what-changed` (text box): body text 14 px (now 12), headings 14 px bold, the box title "What changed" 14 px bold. Keep the exact text. Everything must still fit without clipping inside 398 x 544.

## Rules

1. Follow the Microsoft `powerbi-report-cli` skill (`~/.claude/skills-for-fabric/plugins/powerbi-authoring/skills/powerbi-report-cli`) and read every rule quoted in the record. Use the Data Goblin guides named there for design. Do not use the `pbir` CLI.
2. Run each lookup in the record exactly as written, with `--out docs/report-build/layers/<out>`. Do not edit the outputs.
3. Change only the files in `allowed_paths`. Do not change the record's rules, allowed paths or lookup commands.
4. Validate with `powerbi-report-author validate fabric/rpt_sales_review.Report`. Fix errors in your files. Do not add exceptions or edit `validator_exceptions.json`. If a rule cannot pass, say which one in the handoff. Then write the sha256 of every changed file into `validation.file_hashes` (path relative to the report folder). Write nothing to the report after that.
5. Do NOT run the layer check script. Claude runs it.
6. Never run bare `python` or `node`. Write script files and run them by path. Do not commit.
7. Handoff: `docs/report-build/layers/B3_polish/HANDOFF.md`: for each numbered gap above, done or not done, and how; the validator's last line.
