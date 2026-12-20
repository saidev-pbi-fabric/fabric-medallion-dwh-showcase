# Sales Review, Summary: the 4 KPI trend charts look blank (written 2026-12-15)

Saidev, 2026-12-15: "Why do we not have the KPI or SVG at the top? Not sure, but write it down." No change to the report now ("we don't make changes to PBI now").

## What we know [live 2026-12-15]
- The published Summary page shows 4 cards: Sales $16.34M, Orders 21,287, Buyers 17,427, Sales per Order $768. A Codex Terra read of the screenshot found all 4 trend areas blank (`docs/proofs/design-review/terra_check_two_findings.md`, `summary.png`).
- The report files contain 4 trend visuals: `summary-sales-spark`, `summary-orders-spark`, `summary-buyers-spark`, `summary-order-value-spark`. Each is an `areaChart` (Month Start on the axis, one measure as the value), 116 x 56 px, drawn above its card (z 9000, card z 1000), axes and gridlines hidden, line and fill set to `#1d5fa8`, fill transparency 85, area on.
- The trend visuals have no filter block (`filterConfig` count 0 in `summary-sales-spark/visual.json`). Lesson L22 says they need a `Date[Year]` 2011 to 2013 filter, so the line does not drop to empty months. The local files do not show that filter.
- The trends are normal area charts. A grep of the model and report found 0 SVG measures. "SVG" visuals in tables are the next-round idea, saved in `ROADMAP.md`.
- History: the sparklines were removed once by mistake (L15) and restored (fix commit e27095f). Later polish passes changed card heights and chart padding (commit a82c44d).

## What we do not know (hypotheses, not facts)
1. The published report may differ from the local files (no one compared them in this check). The design review had no published definition.
2. The missing year filter (L22) may leave a tiny or empty line at 116 x 56 px at 80% window scale.
3. A small area chart may draw nothing at the 80% scale of a 1175 x 700 window, while a full-size view shows it.
4. The Summary Year slicer (2013) may interact with the trend charts; the page may need "edit interactions" so the slicer leaves them alone.
5. The earlier proofs (`docs/proofs/html_v2/README.md`) may show whether the trends ever rendered on the published page. Not read yet.

## How to settle it (read only, when Saidev says go)
- Step 1: download the published report definition (script 46) and diff it against `fabric/rpt_sales_review.Report`.
- Step 2: screenshot Summary in a large window and in the Power BI editor; see if the trends render.
- Step 3: compare with the proof pictures from Build 5 to see when they last rendered.
- Only after that: one fix brief to Codex. The fix is a separate decision.
