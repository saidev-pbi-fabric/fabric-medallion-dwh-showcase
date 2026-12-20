# Brief: HTML design v2, two pages (replaces the page list and colours of brief 33)

Owner: Saidev (2026-12-13). Builder: Codex. Reviewer: Claude (independent, read-only), then Saidev looks in Edge at 100%.
Real project practice (Saidev, 2026-12-07): build and review as a real project would. Where the course simplifies, say so in the handoff.

## How this brief relates to brief 33

Read `docs/report-build/33_html_v2_brief.md` first. Its sections "The contract" (items 1 to 7), "Robustness additions" and "Rules" STILL APPLY, with the changes below. Where this brief and brief 33 disagree, THIS brief wins.

## What changed since brief 33 (decisions by Saidev, 2026-12-13, see decisions log 12 and 13)

1. **Two pages, not four:** page 1 Summary, page 2 Growth. Customers and Customer detail are dropped. Do not build them.
2. **Static HTML.** No scripts needed for the pages. Behaviour is written in the behaviour file.
3. **No callout column and no text columns.** A live subtitle line (a text measure in the model) sits under each page title. Chart titles state what the chart shows.
4. **No sparklines.** Cards have value, label and a change line only.
5. **Colours are palette H4, locked.** `docs/mockups/tokens.json` already holds them: accent `#1d5fa8`, series_light `#8a94a6`, series_dark `#4b5565`, tint `#eef3fa`, muted `#595959`, good `#1f7a4d`, bad `#b83220`. Do NOT change colours. Read them from the file. Header is white with a 3 px accent line at the bottom. Highlight series = accent, context series = grey and slate. Good/bad colours only on the small change text, always with an arrow and a sign.
6. **Both pages carry the same two filters** (Year, Country), each 36 px high with a separate label, synced across pages.
7. **Nav:** two buttons (Summary, Growth) as a page navigator.

## Design reference (the layout Saidev approved)

Open these in Edge and match the layout, colours and wording, then fix only what breaks the contract:
- Page 1: block "H4" in `docs/mockups/sketch_palettes3.html`.
- Page 2: `docs/mockups/sketch_page2_h4.html`.
The sketches use placeholder numbers (x). The v2 page must show REAL numbers.

Contract fixes you must apply to the sketches: the cards are 90 px high there, the contract needs 116 px for a card with a change line, so shift the charts down and shorten them; move every box onto the 4 px grid; page margin 16, gap 12; canvas 1120 x 630 (`data-page-width`, `data-page-height`); font in `pt`, Segoe UI only; every visual has the data attributes from brief 33.

## Page 1: Summary

- Title (finding): "Sales grew fast in 2013, but each order is worth less". Live subtitle line under it (text measure, shows a sample sentence in the HTML).
- 4 cards: Sales, Orders, Buyers, Sales per Order. Each with a change line "▲ +x% vs 2012" (percentage, arrow, sign).
- Line chart: sales by month, one line per year (2013 accent and thick, 2012 slate, 2011 light grey). About 60% of the width.
- 100% stacked column: basket orders by year (Bike only, Bike + add-on, Add-on only). About 40% of the width, slim bars, labels on the bars, legend beside.
- Year and Country slicers, page navigator.
- Visual count: at most 10 including slicers and the navigator (this overrides the 8 in brief 33, decided by Claude on 2026-12-13: the old 8 was our own guideline, it did not plan for two slicers and a navigator; the cap of 5 cards stays). Count and state it.

## Page 2: Growth (option B)

- Title: "Growth came from a few countries and categories". Live subtitle line.
- 4 cards: Sales change, Top country share of growth, Top category share of growth, Products that declined.
- Waterfall: sales change by country, 2012 to 2013 (start and end light slate, increases accent, decreases dark slate).
- Top movers: bar chart in two directions (products that gained and lost the most; gainers accent to the right, decliners dark slate to the left, labels with arrow and sign).
- Same Year and Country slicers, page navigator.

## Data rules (important)

- Real numbers only, from `docs/report-build/contract/live_values.json`. NEVER invent a number.
- Page 1 numbers exist in that file. For page 2 the file has sales by country and by category (2012, 2013, change) and the top 10 products by sales, but it may NOT hold the change per product, the "products that declined" count, or the "share of growth" numbers.
- For every number you cannot take from the file: show a clearly marked placeholder in the HTML (`n/a`), add `data-needs-query="true"` to that visual, and list each one in the handoff under "numbers Claude must fetch by query". Claude runs the query and gives you the values. Do not block on it.
- `expected_values.json` for each state (default, one year, one country): fill what the file supports, mark the rest "needs query".

## Model changes the design needs (list in the handoff, do not build them)

Buyers YoY %, Sales per Order YoY %, a live subtitle text measure per page, Sales change, Top country share of growth, Top category share of growth, Products that declined, Product sales change. Saidev decides each one before the Power BI build.

## Deliverables (cut from 11 to 10)

1. `docs/mockups/sales_review_mockup_v2.html` (two pages; the old file stays).
2. `scripts/06_report/23_check_mockup_contract_readonly.py` plus tests: one passing case, one failing case per rule (including the new rules in brief 33).
3. Export script writing `docs/report-build/contract/report_spec_v2.json` (two pages).
4. Screenshots of both pages at 100% in Edge in `docs/proofs/html_v2/`.
5. `docs/report-build/33_html_v2_handoff.md` (keep this name). It ends with an "open decisions" list. That list may hold ONLY the numbers that need a query and the model changes above. Anything else must be decided by you.
6. Use the existing `docs/mockups/tokens.json`. Finish and fix `scripts/06_report/24_tokens_to_theme_WRITE.py` and its test (started in a first run, not reviewed). Regenerate `docs/report-build/contract/mockup_theme_v2.json` from the H4 tokens (the old one holds old colours).
7. `docs/report-build/contract/expected_values.json`.
8. Stress view of both pages: `docs/mockups/sales_review_mockup_v2_stress.html`, with pictures in `docs/proofs/html_v2/`.
9. `docs/report-build/33_html_v2_behaviour.md` (states, interactions with buildable yes or no, property sheet per visual type).
10. `docs/report-build/versions.json`.

DEFERRED (do not build now): the project-neutral standard pieces in `docs/report-build/standard/` (old deliverable 11). They come after the report ships.

## Definition of done

The contract check and all tests pass and you quote their PASS lines in the handoff. Items 1 to 10 exist. Both pages are within the limits (at most 10 visuals including slicers and navigator, at most 5 cards). The handoff open list holds only the allowed items. Saidev looks at normal and stress views in Edge at 100%, says yes, and the design is logged as design v2.

## Rules

1. Work only in the files named above. Do not touch `fabric/` or the semantic model. Do not change `docs/mockups/tokens.json` colours.
2. Never run bare `python` or `node`: write script files and run them by path. Use the repo scratch folder for test files. Do not commit.
3. No employer or client names in any file.
4. If you find a conflict or gap in this brief, take the simplest reading, say so in the handoff and KEEP BUILDING. Do not stop. Stop only for a real blocker you cannot work around.
5. End with the handoff and a short list: what you built, what you could not do, what you are unsure about.
