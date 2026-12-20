# Page 1 build brief (same for arms A, C and F)

Goal: build page 1 "Summary" of the report `rpt_test` from the spec. Page 1 only. Do not add other pages.

## Inputs (read these, do not change them)

- Spec: `docs/report-build/contract/report_spec.json`, `pages[0]`. It has 10 entries with boxes, fields, filters and expected values. Canvas is 1280 x 720 px. Fonts and colours are under `theme`.
- Reference picture: `docs/mockups/sales_review_mockup.html`, page 1. Open it in Edge to see the target.
- Model: semantic model `sm_dwh_sales`. Its definition is in `fabric/sm_dwh_sales.SemanticModel/definition/`. Use only tables, columns and measures that exist there. The report binding in `definition.pbir` is already set. Do not change it.
- Starter: this folder already holds `docs/report-build/starter/rpt_test.Report` (valid, one empty page named `summary`). Copy it to `build/rpt_test.Report` and build there.

## Rules

1. Build only inside `build/rpt_test.Report`. Touch no other path.
2. Every visual matches its spec entry: visual type, box (x, y, w, h in px, within 8 px at most), fields and measures, filters, interaction. The page navigator is three buttons that go to Summary, Growth and Customers. Pages 2 and 3 do not exist yet, so build the buttons and leave their targets empty. Say so in the handoff.
3. Fonts and colours come from the `theme` block of the spec. Use Segoe UI.
4. Give each visual a readable name from the spec entry id (for example `p1-sales-card`). One visual per spec entry. No duplicates.
5. Real project practice (Saidev, 2026-12-07): build and review as a real project would. Where the course simplifies, say so in the handoff.
6. Never run bare `python` or `node`. Write script files and run them by path.
7. Time budget: 45 minutes. If a spec feature cannot be built, say which one and why. Do not fake it.

## Handoff (write to `build/HANDOFF.md`)

- What you built, per spec entry, one line each.
- What you could not build or were unsure about.
- Which validator commands you ran and their last output line.
- Elapsed time and number of fix rounds.

## Arm-specific line (the only difference between arms)

- A: Follow the `powerbi-report-cli` skill. Use the `powerbi-report-author` command line tool for catalog, formatting lookup and validation.
- C: Follow the Data Goblin skills in `~/.claude/plugins/marketplaces/power-bi-agentic-development/plugins/reports/skills/` (create-pbi-report, pbir-format, pbi-report-design). Use the `pbir` command line tool for all edits and validation.
- F: Use no skill and no tool beyond a text editor and file commands. You may read the starter files and the schema URLs.
