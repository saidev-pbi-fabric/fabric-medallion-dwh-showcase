# Phase B scoring checklist (same for every arm)

Fixed before any build starts (2026-12-11). Scored by Claude, with arm labels hidden for items 4 to 6.

1. Authoring support, per spec feature (navigator, slicers, cards with sparkline and delta, line or column chart, stacked column, text box): could the tool or skill author it, yes or no. Recorded apart from item 2.
2. Validator result per arm: `powerbi-report-author validate` and `pbir validate`. Record where they disagree.
3. Inventory: visual count per page equals spec count (10). No duplicate. Each spec entry maps to one visual by type and field bindings.
4. Geometry: each box within 8 px of the spec, no overlap, nothing outside 1280 x 720. Clipping and alignment checked in the rendered page.
5. Numbers: Playwright reads each card and chart value on the published dev report for fixed filter states (no filter, Year 2012, Country Australia) and compares with expected values from the spec and live model queries.
6. Look: screenshot at 1366 px wide in Edge, compared with the mock-up page 1. Fonts, colours, no clipped text.
7. Cost: elapsed time, fix rounds, human help needed, setup effort.
8. Follow-up change test: change one card title through the arm's own method. Check that nothing else changed (git diff).

Result per arm: pass or fail per item, plus one sentence. Close results are repeated in reverse order.
