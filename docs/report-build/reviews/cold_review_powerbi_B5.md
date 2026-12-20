# Cold design review of the Power BI page (build 5, first pass), 2026-12-12

Reviewer: an independent agent with no project context, shown only `powerbi_B5_firstpass.png`. This is the agent's own output, kept as received (shortened headings only). Claude's reading of it is in `docs/report-build/28_decisions_log.md` once decided.

## Summary of the review

First impression: big black KPI numbers, then the dark Summary button, then the blue matrix. Reads as "2013 sales exploded, mostly June to December". The 100% chart is confusing: no link to the KPIs, no takeaway in its title. The bottom text boxes look like footnotes and are easy to skip, yet they hold the answer.

## Top 6 problems

1. No headline. The title is "Summary". Fix: write the finding as the title ("2013 sales +180%, but each order is worth less"), keep Q1 as a subtitle.
2. Explanations sit in a separate strip, far from the visual they explain. Put each note next to its visual.
3. Sparklines are weak: grey, unlabeled, and the 2013 end drops sharply (looks like a crash). Colour them, label the period, or drop them.
4. KPI cards are inconsistent: "vs 2012" is tiny; two cards show raw 2012 values, two show percentages; the red value has no sign or arrow. One format, for example "+180% vs 2012" with an arrow; colour only the meaning.
5. Matrix colour shading mostly says "2013 is bigger", which the KPIs already say. Remove the shading, or use data bars or a seasonality visual.
6. Alignment and space are uneven. Use a 12-column grid with equal gutters.

## Judgements

- Cards: large value and label fine; change line too small and low contrast; sparkline too light and too wide for what it says.
- Matrix: dense. A line chart with 3 lines (one per year) answers "how did months compare" faster.
- 100% stacked column: the 2013 add-on-only block is a good insight; colours blue/red/black; legend far from bars; 2011 and 2012 look almost the same. Direct labels would help.
- Text boxes: not good. Static, read as an appendix, cannot update with filters. Better: a short callout beside each visual, or a smart narrative or a dynamic title from DAX; two or three lines at most.
- Header: two unlabeled "All" dropdowns are unclear; add labels.
- Colour: blue, red, black plus green and red text. Red on "Bike + add-on" and red for a bad KPI mean different things. One accent colour, grey for context, red only for bad. Small grey text fails contrast.

## Proposed layout (1280 x 720)

Header 0,0,1280,64 (finding as title, buttons, 2 labelled slicers). KPI row 24,76, four cards 296 x 96 (value, label, "+x% vs 2012" with arrow). Left 24,188,620,300: line chart of sales by month, 3 years (replaces the matrix). Right 660,188,596,300: 100% stacked column with a takeaway title and direct labels. Below each: a callout text box 60 high. Matrix 24,564,1232,132 as optional detail or move to a drill page. Remove: the four-box strip, the matrix shading, the sparkline drop.

## Top 3 changes

1. Replace the generic title and bottom boxes with a headline finding plus callouts next to the visuals.
2. Make KPI change lines consistent (percentage plus arrow, colour only for bad); drop or fix the sparklines.
3. Replace the shaded matrix with a 3-line monthly chart; label the slicers.

## Claude's check of the review against our files (2026-12-12)

- The sparkline "crash" at the right end is probably a real fault, not a design choice: the brief told the builder to put NO year filter on the sparklines, so the date axis runs past 2013 into empty months. The matrix and chart use a 2011 to 2013 filter. Fix: the same filter on the sparklines (lesson L22).
- The two cards that show raw 2012 values (Buyers, Sales per Order) do so because the model has no YoY % measure for them and we agreed not to change the model. A model change (two measures) would make all four cards consistent: this is a scope change that needs Saidev's yes.
- The reviewer saw the first-pass render (grey sparklines); the colour fix was already running.
