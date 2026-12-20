# Layer 1b and layer 2 brief (Summary page)

Process: `docs/report-build/20_layer-build-plan.md`. Report: `fabric/rpt_sales_review.Report`. Target: `docs/mockups/sales_review_mockup.html`, page 1. Each run builds ONE layer, named in the prompt.

Real project practice (Saidev, 2026-12-07): build and review as a real project would. Where the course simplifies, say so in the handoff.

## Layer 1b: title bar line (record `docs/report-build/layers/01b_title-line.json`)

- `p1-title-bar`: remove its outline (no border on any side). Keep everything else.
- `p1-title-bar-line`: new rectangle shape at x 0, y 51, width 1280, height 1, fill `#d9d9dd`, no outline, z above the title bar, tabOrder -1, alt text "Title bar divider".

## Layer 2: page navigation (record `docs/report-build/layers/02_navigation.json`)

- Three action buttons in a row: `p1-nav-summary` "Summary" at x 640, `p1-nav-growth` "Growth" at x 734, `p1-nav-customers` "Customers" at x 828. All at y 10, width 88, height 32 (6 px gap).
- Text Segoe UI 12 px, weight 600 (Semibold), centred. Shape rounded rectangle, corner radius 4 px, outline 1 px.
- Summary (current page, active look): fill `#17171c`, text `#ffffff`, outline `#17171c`.
- Growth and Customers: fill `#ffffff`, text `#17171c`, outline `#75758a`. Hover: fill `#eeece7`.
- Action: page navigation. Summary goes to page `summary`. Pages Growth and Customers do not exist yet: set the action type to page navigation with no target, and say so in the handoff. Do not create pages.
- Each button has a tooltip with its target page name and alt text "Go to <page> page".

## Rules (both layers)

1. Follow the Microsoft `powerbi-report-cli` skill (`~/.claude/skills-for-fabric/plugins/powerbi-authoring/skills/powerbi-report-cli`) and read every rule quoted in the record. Use the Data Goblin guides named there for design. Do not use the `pbir` CLI.
2. Run each lookup in the record exactly as written, with `--out docs/report-build/layers/<out>`. Do not edit the outputs.
3. Change only the files in `allowed_paths`. Do not change the record's rules, allowed paths or lookup commands.
4. Validate with `powerbi-report-author validate fabric/rpt_sales_review.Report`. Fix errors in your files. Then write the sha256 of every changed file into `validation.file_hashes` (path relative to the report folder). Write nothing to the report after that.
5. Do NOT run the layer check script: your sandbox blocks it. Claude runs it.
6. Never run bare `python` or `node`. Write script files and run them by path. Do not commit.
7. Handoff: `docs/report-build/layers/<layer>/HANDOFF.md`, one line per visual with final x, y, w, h and formatting, gaps, the validator's last line.
