# Page 4 build brief (arm A method, model GPT-6.1 Terra)

Goal: add page 4 "Customer detail" to the report in `build/rpt_test.Report`. It is a hidden drill-through page. Page 1 is already built there. Do not change page 1.

## Inputs (read, do not change)

- Spec: `docs/report-build/contract/report_spec.json`, `pages[3]`. It has 6 entries with boxes, fields, interaction and expected values. Canvas 1280 x 720 px. Fonts and colours: `theme` block. Segoe UI.
- Reference picture: `docs/mockups/sales_review_mockup.html`, page 4.
- Model: `fabric/sm_dwh_sales.SemanticModel/definition/`. Use only tables, columns and measures that exist there. Do not change the report binding.

## What page 4 needs

1. A new page named `customer-detail`, display name "Customer detail", hidden from the page tabs.
2. Drill-through on `Customer[Customer Number]`, keep all filters off. So a user can right-click a customer on another page and open this page.
3. A Back button (action: Back) in the box from the spec.
4. Header cards: Customer Number, Country, Orders, Sales, first order date, last order date, as the spec says.
5. The orders table (Order Number, Date, Sales Lines, Sales, totals row on) and the Sales by Order column chart.
6. The static "How this page works" text box.
7. Visual names come from the spec entry ids, one visual per spec entry (the 6 header cards may be one visual per card, named with the id and a number).

## Rules

1. Edit only inside `build/rpt_test.Report` and `build/HANDOFF.md`.
2. Follow the Microsoft `powerbi-report-cli` skill. Use the `powerbi-report-author` tool for catalog, formatting lookups and validation.
3. Boxes within 8 px of the spec. Full numbers, not shortened (16,344,878, not 16M). Every label and value fully visible. No clipped text.
4. Real project practice (Saidev, 2026-12-07): build and review as a real project would. Where the course simplifies, say so in the handoff.
5. Never run bare `python` or `node`. Write script files and run them by path.
6. Time budget 45 minutes. If a feature cannot be built, say which and why. Do not fake it.
7. Spec open question D6: first and last order dates must come from sales activity, not plain Date[Date] min and max. Say in the handoff how you did it.

## Handoff (append a "Page 4" section to `build/HANDOFF.md`)

What you built per spec entry, what you could not build, validator commands with their last output line, elapsed time, fix rounds.
