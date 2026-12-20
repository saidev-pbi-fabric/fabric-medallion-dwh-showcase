# Build 1 brief: top area of the Summary page

Process: `docs/report-build/20_layer-build-plan.md` (section "Three builds"). Record: `docs/report-build/layers/B1_top-area.json`. Report: `fabric/rpt_sales_review.Report`. Target picture: `docs/mockups/sales_review_mockup.html`, page 1 (header bar and the Sales card). Spec: `docs/report-build/contract/report_spec.json`, page 1 entries `p1-page-navigator`, `p1-year-slicer`, `p1-country-slicer`, `p1-sales-card`.

Real project practice (Saidev, 2026-12-07): build and review as a real project would. Where the course simplifies, say so in the handoff.

## Build these six visuals (and nothing else)

1. Navigation, three action buttons at y 10, width 88, height 32: `p1-nav-summary` "Summary" x 640, `p1-nav-growth` "Growth" x 734, `p1-nav-customers` "Customers" x 828. Segoe UI 12 px semibold, centred, rounded rectangle radius 4 px, outline 1 px. Summary is the current page: fill `#17171c`, text `#ffffff`, outline `#17171c`. Growth and Customers: fill `#ffffff`, text `#17171c`, outline `#75758a`, hover fill `#eeece7`. Action: page navigation. Summary goes to `summary`. Growth and Customers pages do not exist yet: leave the target empty and say so in the handoff. Tooltip and alt text on each.
2. `p1-year-slicer`: dropdown slicer on `Date[Year]`, box x 930, y 8, w 150, h 36. Label "Year" above the box as the slicer header, value "All". Page only, not synced. Look: white fill, 1 px outline `#75758a`, radius 4, Segoe UI 12 px.
3. `p1-country-slicer`: dropdown slicer on `Customer[Country]`, box x 1100, y 8, w 164, h 36. Same look, header "Country", value "All".
4. `p1-sales-card`: new card visual (`cardVisual`) at x 16, y 62, w 303, h 88 with a sparkline. Fields: measures Sales, Sales Prior Year, Sales YoY %. Sparkline axis `Date[Month Start]`. Visual-level filter `Date[Year]` = 2013. Expected: 16,344,878, label "Sales 2013", change "+179.8% vs 2012" (green `#0f7a5c` for a rise). White fill, 1 px outline `#d9d9dd`, radius 8. The number must be fully shown, not abbreviated (not "16M"). Use only tables, columns and measures that exist in `fabric/sm_dwh_sales.SemanticModel/definition/`. Do not change `definition.pbir`.

## Rules

1. Follow the Microsoft `powerbi-report-cli` skill (`~/.claude/skills-for-fabric/plugins/powerbi-authoring/skills/powerbi-report-cli`) and read every rule quoted in the record. Use the Data Goblin guides named there for design. Do not use the `pbir` CLI.
2. Run each lookup in the record exactly as written, with `--out docs/report-build/layers/<out>`. Do not edit the outputs.
3. Change only the files in `allowed_paths`. Do not change the record's rules, allowed paths or lookup commands.
4. Validate with `powerbi-report-author validate fabric/rpt_sales_review.Report`. Fix errors in your files. If the validator rejects the sparkline form (earlier cards got "Unknown role TrendVisualCategory"), find a form it accepts in the card guides. If none exists, keep the card without the sparkline and say so in the handoff. Then write the sha256 of every changed file into `validation.file_hashes` (path relative to the report folder). Write nothing to the report after that.
5. Do NOT run the layer check script. Claude runs it.
6. Never run bare `python` or `node`. Write script files and run them by path. Do not commit.
7. Handoff: `docs/report-build/layers/B1_top-area/HANDOFF.md`: one line per visual with final x, y, w, h and look, every gap, the validator's last line.
