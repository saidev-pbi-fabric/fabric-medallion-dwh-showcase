# Brief: HTML design v2 (the gold standard for the Power BI report)

Owner: Saidev (2026-12-12). Builder: Codex. Reviewer: Claude, then Saidev looks in Edge and says yes or changes it.
Real project practice (Saidev, 2026-12-07): build and review as a real project would. Where the course simplifies, say so in the handoff.

## Why

The first design (`docs/mockups/sales_review_mockup.html`) is too wide for the work it does and does not look great. Two independent cold design reviews (`docs/report-build/reviews/`) agree on what is weak. The HTML must now be the GOLD STANDARD: it must look great, and everything in it must be buildable in Power BI exactly as drawn, so that the Power BI build needs no design work and no extra rounds.

## The contract: HTML equals Power BI, in the same units

1. **Canvas.** One fixed-size container per page, size in pixels, top-left origin, the same as a Power BI page (Page size > Custom, in pixels). Default 1120 x 630 px (16:9, tighter than the old 1280 x 720). The builder may propose another size in the same 16:9 ratio, maximum width 1200, if it looks clearly better. State the final size in a `data-page-width` and `data-page-height` attribute on each page container. **1 HTML pixel = 1 Power BI pixel.** The HTML is viewed at 100% zoom, never scaled.
2. **Every visual is one element with data attributes**, absolutely positioned with `left`, `top`, `width`, `height` in px, equal to its attributes:
   `data-visual-id`, `data-pbi-type` (Power BI visual type: `cardVisual`, `areaChart`, `pivotTable`, `columnChart`, `hundredPercentStackedColumnChart`, `lineChart`, `slicer`, `actionButton`, `textbox`, `shape`), `data-x`, `data-y`, `data-w`, `data-h`, `data-z`, `data-fields` (table[column] and measures), `data-filter` (visual-level filters), `data-interaction` (cross-filter on or off), `data-tooltip` (fields shown), `data-format` (number format, for example `#,##0` or `+0.0%;-0.0%;0.0%`), `data-alt` (alt text), `data-tab` (tab order number), `data-states` (what shows when empty or filtered to zero), `data-sort` (sort field and direction), `data-null` (how a blank shows).
3. **Units and fonts for text: points (`pt`) and Power BI fonts only.** Font sizes in `pt` in the CSS (1 pt = 1.333 px). Use ONLY fonts that Power BI offers in its font list, so nothing is decided later. Default and only family: `Segoe UI`, with three weights that map one to one: weight 400 = "Segoe UI", weight 600 = "Segoe UI Semibold", weight 700 = "Segoe UI" with bold on. The CSS names the family exactly `'Segoe UI'` (or `'Segoe UI Semibold'`) with no fallback stack, and the screenshots are taken in Edge on Windows, where this font exists. Before you start, check on Microsoft Learn (and in `docs/report-build/contract/report_spec.json` theme block) which fonts the Power BI font list holds; if you think a second family helps (for example a number font), use one from that list and say so in the handoff. The contract check allows only the listed families and weights. Use at most 5 sizes on a page (for example 21 pt value, 14 pt title, 10 pt body, 9 pt label, 8 pt note) and say which visual type each is for.
4. **Grid.** Positions and sizes are multiples of 4 px; page margin 16 px; gap between visuals 12 px; the same gap everywhere. No element may leave the canvas or overlap another (except a sparkline placed on its card, and a label placed on its slicer).
5. **Colours are theme tokens** (CSS variables), the same set the Power BI theme uses: the page background, white panels, text `#17171c`, muted `#75758a`, border `#d9d9dd`, accent blue `#4c6ee6`, and a small named palette for series. Red only for a bad change. Every text colour and series colour must have enough contrast (white labels need a series colour of at least 4.5 to 1; Power BI ignored per-series label colours in our tests).
6. **Only what Power BI builds well.** Use only the visual types above and our proven recipes in the playbook (`<local path>`; read-only): card with change line (needs about 116 px height), sparkline as a separate small area chart beside the card (about 116 x 52, same date filter, no axes), compact slicer 36 px high with a separate label, 1 px divider with an explicit outline, white-on-series data labels. Do NOT draw: a sparkline inside a card, two-line matrix cells, a heatmap legend bar, freely placed data labels, custom fonts, shadows, blur, gradients on panels, rounded text bubbles. Minimum sizes: textbox 24 px high, button 32 px high, slicer 36 px high, card with change line 116 px high, chart at least 200 x 160 px.
7. **Interactions and tooltips are part of the design.** For each visual write what a click does and what the default tooltip shows (`data-interaction`, `data-tooltip`).

## Design principles (from the two cold reviews and Saidev's own feedback)

- A bold headline title that states the finding. Short subtitle with the period.
- One hero visual and a clear order: KPI row, then the hero, then supporting visuals. Not a flat grid of equal boxes.
- No page-wide stretched visuals. Narrower columns, tighter spacing, nothing that looks "too wide". Chart bars slim.
- Replace the big "What changed" text box with 2 or 3 short callouts placed next to the visual each explains (a text box of two lines at most, or a card with a measure). No wall of text.
- A line chart of sales by month with one line per year can replace the heat-map matrix on the Summary page; the matrix moves to the Growth page (as a table of values). Keep one measure per cell.
- All four KPI cards use one format: value, label, change line with an arrow and a percentage (`▲ +179.8% vs 2012`), colour only for the meaning. This needs two model measures (Buyers YoY %, Sales per Order YoY %): list them as "needs a model change" in the handoff; Saidev decides.
- Filters have labels. Say what the Year filter does to the cards that are fixed to 2013 (decision needed, give a recommendation).
- Colours carry meaning: one blue family, grey for context, red only for bad.

## Pages

The 4 pages of `docs/report-build/contract/report_spec.json` (Summary, Growth, Customers, Customer detail, the last one hidden with a Back button). Keep every business number: they come from `docs/report-build/contract/live_values.json`. Do not invent numbers.

## Deliverables

1. `docs/mockups/sales_review_mockup_v2.html` (the old file stays as it is).
2. `scripts/06_report/23_check_mockup_contract_readonly.py`: reads the HTML, fails if a visual lacks a data attribute, leaves the canvas, overlaps another, is off the 4 px grid, is below a minimum size, uses a font size not in `pt` or not Segoe UI, or uses a colour outside the token list. With a header comment (what, prerequisites, how to run, expected output) and a test file with one passing and four failing cases.
3. Export: update or copy `scripts/06_report/01_extract_mockup_readonly.py` so that it reads the data attributes and writes a new `docs/report-build/contract/report_spec_v2.json` (page size, every visual with type, x, y, w, h, fields, filters, interactions, tooltips, formats, colours, fonts in pt). The Power BI build later reads only this file.
4. Pictures: a screenshot of each page at 100% in Edge (`docs/proofs/html_v2/`), saved with the script `scripts/06_report/16_capture_mockup_region_readonly.js` or its generic playbook version.
5. `docs/report-build/33_html_v2_handoff.md`: what changed from v1 and why, every decision that needs Saidev, and every place where the design is NOT buildable exactly (should be none). It ends with the "open decisions" list, which must be empty.
6. `docs/mockups/tokens.json` (colours, fonts, sizes, radius; the HTML reads it) and `scripts/06_report/24_tokens_to_theme_WRITE.py` (writes the Power BI theme file from it; writes only to `docs/report-build/contract/`). Header comment and a test.
7. `docs/report-build/contract/expected_values.json`: every number each visual shows, per filter state (default, one year, one country), taken from `live_values.json`. Never invented.
8. A stress view of every page (long names, blanks, zeros, negatives, 12 versus 36 months, many categories): `docs/mockups/sales_review_mockup_v2_stress.html` or a `?stress=1` mode, with pictures in `docs/proofs/html_v2/`.
9. `docs/report-build/33_html_v2_behaviour.md`: (a) a table of states per visual (empty, filtered to zero, cross-highlighted), (b) the interactions list with buildable yes or no, (c) the property sheet per visual type (bar gap, axis range, series colours, label colours, padding, number format, sort, null display, label length). Every row cites a recipe or says "no recipe yet".
10. `docs/report-build/versions.json` (the version pin).
11. **Reusable standard pieces, written project-neutral** (no project, client or table names), in `docs/report-build/standard/`: `MOCKUP_STANDARD.md` (the generic rules: canvas in px, pt fonts, Power BI fonts, 4 px grid, data attributes, tokens, buildable-only list, minimum sizes), `CHECKLIST.md` (states, data stress, interactions, accessibility, acceptance test, zero open decisions), `starter_mockup.html` (canvas, tokens, and one sample of each recipe visual with all data attributes, on fictional data), and a short "use without scripts" note (everything works as plain files: how to do each check by hand). These are copied into the playbook later, only after Saidev says yes. Nothing is pushed.

The contract check (item 2) must ALSO fail on: a missing `data-alt` or `data-tab`, any text contrast below 4.5 to 1, a font below 8 pt, more than 8 visuals or more than 5 KPI cards on a page, a colour or font that is not in `tokens.json`, and a missing entry in `expected_values.json` for a number shown. One failing test case for each new rule.

## Robustness additions (from two independent reviews, 2026-12-12)

Each item removes a decision from the Power BI build. All must be in the HTML and in `report_spec_v2.json`.

1. **Tokens in one file.** Colours, fonts, sizes, radius in `tokens.json`; the HTML reads them as CSS variables and a script writes the Power BI theme file from the same tokens. No colour is chosen twice.
2. **Real numbers and expected values.** Every visual shows real numbers from `live_values.json`. A table lists the expected values per filter state (default, one year, one country). The Power BI render is checked against it.
3. **Data stress state.** A second view of each page with long names, blanks, zeros, negatives, 12 versus 36 months, and many categories. The design must survive it.
4. **States.** For each visual write what Power BI shows when the data is empty, filtered to zero, or cross-highlighted (Power BI highlights differently from an HTML hover). Do not design a state Power BI cannot show.
5. **Interactions list.** Every click, slicer sync, drill, bookmark, tooltip page and page link is listed and marked buildable or not buildable. Not buildable = remove it from the design.
6. **Property sheet per visual type** (from the recipes): the settings the HTML must fix (bar gap, axis range, series colours, label colours, padding, number format, sort order, null display, label length).
7. **Accessibility:** alt text and tab order for every visual as data attributes; contrast ratio at least 4.5 to 1 for all text; minimum font 8 pt; a palette that works for colour-blind readers (do not rely on red against green: add arrows).
8. **Performance limit:** at most 8 visuals per page and at most 5 KPI cards.
9. **Acceptance test:** (a) every box within 4 px of the spec, (b) every number equals the expected-values table, (c) a side-by-side screenshot of the Power BI page and the HTML at the same size, signed off by Saidev.
10. **Zero open decisions** before sign-off: a list at the end of the handoff must be empty.
11. **Version pin:** write the date, the Power BI service or Desktop version, the report format (PBIR) schema version and the tool versions the design was checked against into `docs/report-build/versions.json`.

## Definition of done

The contract check and all its tests pass, items 1 to 11 of the deliverables exist, the open-decisions list is empty, Saidev has looked at the pages in Edge at 100% (normal and stress views) and said yes, and the design is logged as design v2 in `docs/report-build/28_decisions_log.md`. After that the HTML is the gold standard: the Power BI build follows `report_spec_v2.json` without design changes. Any later deviation is a lesson in the lessons log.

## Rules

1. Work only in the files named above. Do not touch `fabric/` (the report) or the semantic model.
2. Open local pages in Edge with an encoded file link (the folder name has an ampersand). Never run bare `python` or `node`: write script files and run them by path. Do not commit.
3. Use the repo scratch folder for any test files. Handoff as above.
