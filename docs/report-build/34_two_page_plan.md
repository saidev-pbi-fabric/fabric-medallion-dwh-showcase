# Two-page report plan (proposal for Saidev's yes)

Written 2026-12-13. Status: PROPOSED. Nothing here is agreed until Saidev says yes. Facts are tagged [live] (checked today), [review] (from the cold review, to verify against `live_values.json`) or [open].

## 1. The business problem the 2 pages solve

Fictional company, sales model on gold (bikes plus add-ons, 2011 to 2013).
A manager asks two questions in order:
1. Page 1, Summary: "How did sales do, and is the growth healthy?"
2. Page 2, Growth: "Where did the growth come from: which country, which category, which product?"

Story in one line: sales grew very fast in 2013 [review: about +180%], but each order is worth less. Page 1 shows that. Page 2 shows who and what caused it, so the manager knows where to act.

A reader of the whole project sees: data moves from files to a report, the report answers a real question, and each number can be traced back to gold.

## 2. Page 1 changes (the page already built in Power BI)

Style fixes (no yes needed):
- The 100% stacked column chart: the three bars are too wide. Make the bars narrower (larger gap), keep the chart tight, add direct labels, put the legend next to the bars.
- KPI change lines: larger, higher contrast, always a percentage with an arrow, red only for a bad change.
- Sparklines: same date filter as the cards, so no empty right end.

Scope changes (need your yes, tick each):
- [ ] Replace the 4 bottom text columns with 2 or 3 short callouts placed next to the visual they explain. Reason: they read like an appendix and cannot follow the filters.
- [ ] Replace the matrix with a line chart of sales by month, one line per year. Reason: the matrix shading only says "2013 is bigger", which the cards already say. The matrix moves out, not to a new page.
- [ ] Write the title as the finding, with the question as a subtitle.
- [ ] Add the 2 measures (Buyers YoY %, Sales per Order YoY %) so all 4 cards show a percentage change.

## 3. Page 2: which page? (my recommendation: Growth, cut to 4 visuals)

| Option | What it answers | Cost and risk |
|---|---|---|
| Growth (recommended) | Where did growth come from | Waterfall bindings are an open decision, the scatter chart is the hardest visual |
| Customers | Who buys, how concentrated | More new measures, two disconnected-table selections need extra logic |
| Both, as 2 pages | Full story | Not 2 pages, breaks your limit |

Growth, cut down:
1. Waterfall: sales change by country.
2. Waterfall or bar: sales change by category.
3. Top 10 products table with data bars.
4. One callout: what the 3 views show together.
The scatter chart (markets) is dropped. It is the costliest visual and adds the least.
Customers and Customer detail are dropped. They stay in the spec as "later".

## 4. HTML: static or interactive? (my honest opinion)

Fact [live]: your v1 mock-up is static. It has no script and one hover rule.

Recommendation: static pages, plus a written behaviour table.
- Power BI needs positions, sizes, fonts, colours, numbers and formats. A static page carries all of that.
- Behaviour (what a slicer click does, what a hover shows) goes in a table next to the page, with expected numbers for 3 states (default, 2013, one country). Yesterday's brief already asks for this.
- A stress view (long names, blanks, zeros) is a second static file.
- Interactivity costs tokens and does not reach Power BI. Add a clickable version later only for the showcase site, after the report ships.

What the HTML must carry (from yesterday, kept): pixel canvas, one element per visual with attributes, Power BI fonts only, 4 px grid, tokens file, real numbers, buildable visuals only, at most 8 visuals and 5 cards, contrast at least 4.5 to 1, version pin, zero open decisions.

Cut from the 11 deliverables for 2 pages (PROPOSED): keep tokens, mock-up, stress view, contract check with tests, spec export, screenshots, behaviour note, handoff. Move the portable standard files and the version pin to the playbook repo, later.

## 5. Order after your yes

1. You tick the scope changes in section 2 and pick the page in section 3.
2. Claude cuts the brief to 2 pages and writes the final change list.
3. Codex builds the 2 HTML pages in one run (background, one pass).
4. Contract check, independent review, you look in Edge.
5. Power BI: update page 1, build page 2. One build, one picture, one fix round each.
