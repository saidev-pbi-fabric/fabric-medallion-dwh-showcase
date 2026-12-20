# Visual audit, both pages (2026-12-13)

Source: my own render of the published report, taken after the last commit. Your view may differ (zoom, saved filters). Nothing here is fixed yet. This list only proposes.

## Summary page

| Visual | What I see | Proposed fix |
|---|---|---|
| Headline | Fine | None |
| Subtitle strips (2) | White strips on the grey page. Text touches the left edge | Transparent background, 6 px left padding |
| Buttons | Fine | None |
| Year, Country slicers | Clean in my render. You see grey tabs | Test at 80 percent zoom, then fix the cause |
| 4 KPI cards | Label close to the top edge. "21.287" may show a period instead of a comma | Card height 120, more top padding, zoom check on the number |
| 4 sparklines | Fine | None |
| Sales by month | Title touches the left edge. Month names long and rotated | 12 px padding. Short months later (model change) |
| Basket chart | Legend at the bottom, the line chart legend is top right. Title touches the edge | Move the legend to top right, 12 px padding |

## Growth page

| Visual | What I see | Proposed fix |
|---|---|---|
| Subtitle strips, buttons, slicers | Same as Summary | Same as Summary |
| 4 KPI cards | Same label spacing issue | Same as Summary |
| Waterfall | Legend top left, not top right. Axis shows a plus sign. An "n/a" bar | Legend top right, 12 px padding. Axis and n/a need a decision |
| Top movers | Names cut off. Arrows grey. Labels small | Wider name area, try coloured arrows, 9 pt labels |

## Across all visuals

1. Chart titles touch the left edge. Set 12 px padding on every chart.
2. Legend place differs. Put every legend top right.
3. Card height and slicer cause need a test at your zoom first.
