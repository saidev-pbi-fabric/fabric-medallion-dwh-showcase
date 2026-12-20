# Build 8c fix round handoff

1. Subtitle: Copied the Sales card's Date[Year] = 2013 visual filter to the subtitle card, with a distinct filter name. Confirm the text and clipping in a fresh render.
2. Currency: Restored the display units and precision from commit 12f8ea8: millions with two decimals for Sales, whole units for Sales per Order, and millions with one decimal for the monthly value axis. Removed the non-rendering custom formats. A missing dollar sign is acceptable.
3. Basket labels: Removed the Bike only per-series override. The remaining common setting enables white 8 pt labels for all series, including Bike only. Confirm the percentages in a fresh render.
4. Header band: The rectangle already had a white fill, zero fill transparency, no outline, and the requested 1120 by 64 position. Its z-order was -1000. Changed it to 0, the authoring guide's recommended container layer. The accent line starts at y 64, outside the band. Confirm the white band and foreground ordering in a fresh render.

Validator last line:

```json
{"data":{"result":"failed","errorCount":2,"warningCount":2,"reportPath":"<local path>","diagnostics":{"PBIR_SLICER_HEIGHT_BELOW_FLOOR":{"severity":"error","items":[{"message":"Dropdown slicer height 36px < 48px minimum (selector 32 + padding 8/8). Header or selector will be clipped. See slicers.md § Sizing: <local path>","file":"<local path>"},{"message":"Dropdown slicer height 36px < 48px minimum (selector 32 + padding 8/8). Header or selector will be clipped. See slicers.md § Sizing: <local path>","file":"<local path>"}]},"PBIR_TEXTBOX_HEIGHT_BELOW_FLOOR":{"severity":"warning","items":[{"message":"Textbox height 16px may be too small for 10.67pt font with 0+0px padding (min 18px to avoid scrollbar): <local path>","file":"<local path>"},{"message":"Textbox height 16px may be too small for 10.67pt font with 0+0px padding (min 18px to avoid scrollbar): <local path>","file":"<local path>"}]}}}}
```

The validator failed on the two approved slicer height errors and reported two textbox height warnings. The 20 recorded lookups ran. No layer check, publish, or commit was run. A fresh screenshot and independent rendered review remain required; the current screenshot predates these changes.

Known limits: Month names remain full and rotated because the Date table has no short month column and a calculated column is not allowed in Direct Lake. The change line has no arrow because the card has no arrow format.

Real-project practice: The fixed 2013 story and prescribed presentation simplify the course. In production, confirm the story and formats under slicer selections, test empty and partial data, and have an independent reviewer check accessibility and the rendered report.

