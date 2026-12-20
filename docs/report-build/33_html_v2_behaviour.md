# HTML v2 behaviour and property sheet

The static stress copy uses fictional test values. Each visual carries `data-stress`; the page itself labels all figures as test values. Power BI renders and interactions still need verification in the actual report. The checker accepts the stress copy; it does not inspect clipping, data accuracy, or whether an SVG can be reproduced natively.

## States by visual

A blank result depends on the measure and visual settings; Power BI may show `(Blank)`, no data, or an empty chart. Zero is distinct from BLANK. Cross-highlighting applies only where a source interaction and visual support it; the current chart metadata disables chart interactions. Slicers filter rather than cross-highlight.

| Visuals | Empty | Filtered to numeric zero | Cross-highlighted | Recipe |
|---|---|---|---|---|
| Summary and Growth headings | Static title stays; subtitle measure may be blank | Measure may show zero if formatted for it | No highlight | no recipe yet |
| Both navigators | Buttons remain | Buttons remain | Not applicable | no recipe yet |
| Both Year and Country slicers | Empty choices or `(Blank)` where present | Zero is a selectable member only if present | No highlight; selection filters | dropdown-slicer-compact |
| Summary Sales, Orders, Buyers and Sales per Order cards | Blank measure shown by card's configured blank treatment | 0 in each measure's format; undefined ratio can be blank | Card updates only if a source interaction is enabled; no partial shading | card-change-value |
| Four Summary area sparklines | Empty plot | Baseline for zero points | Off in this design | sparkline-beside-card |
| Summary monthly line | Empty plot | Zero points on baseline | Off in this design; filtered values redraw | no recipe yet |
| Summary basket | Empty plot | No proportional segment when denominator is zero | Off in this design; filtered values redraw | no recipe yet |
| Growth Sales change, country share, category share and declined products cards | Blank when measure returns BLANK | 0 in configured format; undefined share may be blank | Card updates only if a source interaction is enabled; no partial shading | card-change-value |
| Growth waterfall | Empty plot | Zero-height steps where supported | Off in this design; filtered values redraw | no recipe yet |
| Growth movers | Empty plot | Zero-length bars; label visibility is automatic | Off in this design; filtered values redraw | no recipe yet |

## Interactions

| Interaction | Buildable | Detail | Recipe |
|---|---|---|---|
| Year and Country slicer synchronization between pages | Yes | Sync matching fields and visibility in Power BI; test selections on both pages. | dropdown-slicer-compact |
| Page navigator | Yes | Native page navigator for Summary and Growth; selected-state styling requires a render check. | no recipe yet |
| Visual tooltips | Yes | Default tooltips can show bound fields; exact contents and truncation need a render check. | no recipe yet |
| Sparkline does not filter | Yes | Disable its outbound interactions; slicers can still filter it. | sparkline-beside-card |
| Chart cross-filter or cross-highlight | Yes | Available for supported visual pairs, but disabled by this design's chart metadata. | no recipe yet |
| Drill, bookmarks, tooltip pages | No | None is specified in this design; do not add an invented action. | no recipe yet |

## Properties by visual type

Settings below describe the target. Auto sizing, wrapping, labels and supported formatting must be checked in the report. A dash means not applicable, not a verified Power BI setting. Colours are H4 tokens. Long labels may be truncated automatically; full text belongs in the tooltip.

| Type | Bar gap / axis range | Series and label colours | Padding / number format | Sort / null / label length | Recipe |
|---|---|---|---|---|---|
| Card | Gap and axis: none | Value text #17171c; change #1f7a4d or #b83220 with arrow and sign | Target 10 px; currency $0.00M or $0, counts #,##0, change +0.0%;-0.0%;0.0% | None; BLANK uses card treatment; wrap or truncate long names | card-change-value |
| Area sparkline | Gap: none; independent automatic y scale, month x scale | Accent #1d5fa8, light accent fill; axes and labels hidden | Target 0 px; value format follows card | Month ascending; blank creates gap if supported; no labels | sparkline-beside-card |
| Line chart | Gap: none; x month, y starts 0, target $0M to $2M for sample, auto under filters | 2013 #1d5fa8, 2012 #4b5565, 2011 #8a94a6; axis text #17171c | Target 10 px; axis $0.0M, tooltip currency | Month chronological; blank gap; abbreviate month labels | no recipe yet |
| 100% stacked column | Slim columns; native spacing setting; axis 0% to 100% | #8a94a6, #4b5565, #1d5fa8; dark label with light outline in drawing | Target 10 px; whole percent, tooltip #,##0 | Year ascending; missing rows are unknown, not assumed zero; suppress labels when no room | no recipe yet |
| Waterfall | Slim steps; auto axis includes zero and totals | Increase #1d5fa8, decrease #4b5565; requested total #8a94a6; label #17171c | Target 10 px; signed currency in millions | Change descending; BLANK omitted; abbreviate country labels and show full name in tooltip | no recipe yet |
| Two-direction bar | Slim bars; diverging axis includes zero | Gains #1d5fa8, declines #4b5565; labels #17171c | Target 10 px; signed currency in thousands | Top 3 positive and bottom 3 negative; blank omitted; truncate names with tooltip | no recipe yet |
| Slicer | None | Text #17171c, white surface | 0 px internal per recipe; year integer, country text | Year ascending; country alphabetical; `(Blank)` if exposed; truncate long selection with full name in dropdown | dropdown-slicer-compact |
| Navigator | None | Selected tint #eef3fa; text #17171c | Target button padding 9 px vertical and 10 px horizontal; text | Page order; null not applicable; short page names | no recipe yet |

## Native fidelity limits

- Waterfall total colours: the exact separate start and end total treatment is not proven. Closest: native waterfall with its available total colour and a single total, or a native column chart for start and end beside a change chart. Verify the native visual before choosing.
- Two-direction top movers: a native diverging bar can display signed values, but the combined top-three and bottom-three selection and per-direction colour and label placement are not proven as drawn. Closest: two native bar charts with separate top and bottom filters, or a single signed bar with a ranking measure and supported formatting.
- Sparkline overlay: the proven recipe places a separate area visual beside a card. The exact overlaid drawing is not proven; use the beside-card recipe, or remove the sparkline. The two-page brief says no sparklines, while the existing build includes four. This stress copy preserves the current build for review.
- The basket's dark labels with light outline and exact segment label placement are not proven in the native visual. Use supported data-label colours and automatic placement, or turn labels off and rely on tooltips.
