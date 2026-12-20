# Layer 1 brief: page frame and title (Summary page)

Build only layer 1 of the Summary page in `fabric/rpt_sales_review.Report`. The process is in `docs/report-build/20_layer-build-plan.md`. The layer record is `docs/report-build/layers/01_page-frame.json`.

Real project practice (Saidev, 2026-12-07): build and review as a real project would. Where the course simplifies, say so in the handoff.

## Target (from the HTML mock-up, `docs/mockups/sales_review_mockup.html`, page 1)

- Canvas 1280 x 720 px. Page background `#eeece7`.
- Theme: a custom theme file from the spec tokens in `docs/report-build/contract/report_spec.json` (`theme`). Background `#ffffff`, foreground `#212121`, data colours in this order `#17171c`, `#4c6ee6`, `#d94f30`, good `#0f7a5c`, neutral `#75758a`, bad `#d94f30`. Font Segoe UI everywhere. Register the theme in `report.json` and put the file under `StaticResources/RegisteredResources/`.
- `p1-title-bar`: a shape (rectangle) at x 0, y 0, width 1280, height 52. Fill `#ffffff`, no transparency. A 1 px bottom line `#d9d9dd` (a second thin shape is not allowed in this layer, so use the shape outline or describe the gap in the handoff).
- `p1-title`: a textbox with "Summary", at x 16, y 6. Segoe UI Semibold (weight 600), 19 px, colour `#17171c`, one line.
- `p1-subtitle`: a textbox with "Q1: how sales, orders, buyers and sales per order moved, 2011 to 2013 (KPI cards show 2013 against 2012)", at x 16, y 31. Segoe UI 12 px, colour `#75758a`, one line, no wrap or clipping.
- Textboxes have no background, no border, no padding that moves the text. Title and subtitle have `tabOrder` -1 and alt text.
- Leave room on the right of the bar for later layers: the navigator starts at x 640, the slicers at x 930. Title and subtitle boxes must end before x 630.

## Rules

1. Follow the Microsoft `powerbi-report-cli` skill (`~/.claude/skills-for-fabric/plugins/powerbi-authoring/skills/powerbi-report-cli`). Read every rule quoted in the layer record. Use the Data Goblin guides named there for design. Do not use the `pbir` CLI.
2. Run each lookup command in the record exactly as written, with `--out docs/report-build/layers/<out>`. Do not edit the outputs.
3. Change only the files in `allowed_paths`. Do not change `definition.pbir`, `pages.json` or the layer record's rules, allowed paths or lookup commands.
4. Validate with `powerbi-report-author validate fabric/rpt_sales_review.Report`. Fix errors in your files. Then write the sha256 hash of every file you changed into `validation.file_hashes` in the record (path relative to the report folder). Write nothing to the report after that.
5. Run `python scripts/06_report/14_check_layer_readonly.py docs/report-build/layers/01_page-frame.json`. It must print `LAYER 01_page-frame: PASS`. If it fails, fix and repeat, and add 1 to `fix_rounds` for each new try. Stop after 2 fix rounds.
6. Never run bare `python` or `node`. Write script files and run them by path. Do not commit.

## Handoff (write to `docs/report-build/layers/01_page-frame/HANDOFF.md`)

- What you built, one line per visual, with the final x, y, width, height and font values.
- What does not match the target and why.
- The validator's last line and the check's last line.
- Fix rounds used.
