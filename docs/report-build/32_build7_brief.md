# Build 7 brief: label contrast on the basket chart (lesson L24)

Process: `docs/report-build/20_layer-build-plan.md`. Record: `docs/report-build/layers/B7_label-contrast.json`. Report: `fabric/rpt_sales_review.Report`. Read first: `docs/report-build/lessons/LESSONS.md` (L21 to L24) and the current render `docs/proofs/layers/B6_polish2/pbi/default_canvas.png`.

Real project practice (Saidev, 2026-12-07): build and review as a real project would. Where the course simplifies, say so in the handoff.

## The one gap

In the chart `p1-basket-orders-by-year-and-basket-type`, the data label on the light-blue series ("Bike + add-on", `#99adf2`) renders WHITE (for example "39.94%" in 2013). White on light blue has weak contrast. The brief for build 6 asked for a dark label there, and the build said "confirm in a render": the override was not applied.

## Fix

Make that series' data labels dark `#17171c`. Keep the labels on the blue series (`#4c6ee6`) and the grey series (`#75758a`) white. Try this first: per-series label formatting with a series selector (see `references/authoring/cartesian*.md` on `labels`, and the lookups; the series selector form is `{"metadata": "<series query reference>"}` or a data-point selector, whichever the guides show). If the series selector does not apply in the render, say so in the handoff and use this fallback: darken the light-blue series colour so that white labels reach a contrast of at least 4.5 to 1 (for example `#3a57c4`), and keep the series visibly lighter than the "Bike only" blue `#4c6ee6`; if that is impossible, make the series `#17171c` text with the colour as it is by switching ALL labels to dark and lightening the grey series to `#b4b4c0`. State which route you took.

Change nothing else in this chart or any other visual.

## Rules

1. Follow the Microsoft `powerbi-report-cli` skill and read every rule quoted in the record. Do not use the `pbir` CLI.
2. Run each lookup in the record exactly as written, with `--out docs/report-build/layers/<out>`. Do not edit the outputs.
3. Change only the files in `allowed_paths`. Do not delete anything. Do not add validator exceptions.
4. Validate with `powerbi-report-author validate fabric/rpt_sales_review.Report`. Then write the sha256 of every changed file into `validation.file_hashes` (path relative to the report folder). Write nothing to the report after that.
5. Do NOT run the layer check script. Claude runs it.
6. Never run bare `python` or `node`. Do not commit.
7. Handoff: `docs/report-build/layers/B7_label-contrast/HANDOFF.md`: which route you took, and the validator's last line.
