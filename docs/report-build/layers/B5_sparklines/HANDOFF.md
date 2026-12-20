# B5 sparklines handoff

Status: built, not fully validated. The report validator fails on existing slicers outside this layer. Rendered review is pending.

1. Cards: height set to 116; right padding reserves the space for the trends. Existing values, filters and reference labels remain. Label fit and the visible change line need render verification.
2. Sparklines: four area charts bound to Date[Month Start] and the four Sales measures, with hidden axes, labels, legend, header, border and background, and 85% fill transparency. Auto-scaling is requested; NoFilter entries cover every other page visual. The validator reported no interaction errors. There is no visual-level year filter; page slicers can still filter the trends, so 36 months is not guaranteed when a year is selected. Actual rendering, layering, color and accessibility need review.
3. Matrix and basket chart: moved and resized to the brief's boxes.
4. Basket columns: category inner padding set to 60%, preserving existing labels, colors and axis configuration. Actual width requires a render.
5. Text strip: moved and resized; heading and body set to 13px. Text is unchanged. Clipping needs a render check.

The validator reports two pre-existing slicer height errors and a title height warning, all outside allowed paths. No exceptions were added. A successful validation and a fresh screenshot review are required before calling this layer finished. The course's fixed 2013 cards and static narrative simplify a real report: selecting a year can make them inconsistent with other visuals, and static explanations do not update with filters. Review filter behavior, clipping and accessibility with real users and data.

The layer check was not run and no commit was made. The choice to use a separate native area chart follows the approved brief; simplifying to cards alone would remove the requested trends. No published report was changed.

Validator last line:

```json
{"data":{"result":"failed","errorCount":2,"warningCount":1,"outFile":"<local path>"}}
```
