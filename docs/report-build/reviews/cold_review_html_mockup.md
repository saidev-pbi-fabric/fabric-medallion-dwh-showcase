# Cold design review of the HTML mock-up (page 1), 2026-12-12

Reviewer: an independent agent with no project context, shown only `html_mockup_page1.png`. Output kept in short form.

First impression: "sales grew massively, mostly through add-ons". The eye goes to 16,344,878, then the dark 2013 column, then the dense blue matrix. Nothing says "so what" at the top.

## Top 6 weaknesses

1. No single takeaway. A bold headline title; drop the small "Q1:" subtitle.
2. The matrix is a number wall (36 cells x 2 lines). One measure in the heatmap; orders in a tooltip.
3. The "What changed" box is dense, static prose that cannot update with filters. Use 3 to 4 short callouts or insight cards.
4. Chart colours (black, red-orange, blue) carry no meaning; red on "Bike + add-on" reads as bad. One blue family, a teal or grey for add-ons, red only for negative.
5. Flat hierarchy: all panels have equal weight. KPI strip plus one hero visual; shrink the rest.
6. Sparklines are decorative: no label, no axes, no period.

## Judgements

KPI cards: number, label, delta clear. "+551.2% vs 2012" next to a 3-year sparkline is confusing (different periods). Matrix: good colour scale, but two-line cells cost legibility. 100% stacked column: right chart for the story, but 2011 and 2012 are almost all one colour, black is too heavy, the "62 (1.9%)" label floats. Text box: weak (read-only, stale, memo-like). Header fine; the Year slicer conflicts with the fixed "2013 vs 2012" cards (what happens when Year = 2011?). Red/green deltas are colour-only: add arrows. Blue-on-blue text contrast borderline.

## Hard or unrealistic in native Power BI

Sparklines inside a card (use separate small charts); two-line matrix cells (needs a text measure and loses the heatmap on line 2: simplify); the heatmap legend bar (not native); free label positions like "62 (1.9%)"; rich bold-led bullets in one box (not data-driven: use card visuals with measures).

## Proposed layout (1920 x 1080, 16:9)

Header with headline and slicers; a one-line takeaway strip; KPI row of 4 cards with a small line chart at the right 40%; hero left stacked column; hero right matrix (sales only); right column of 3 insight cards; bottom strip with a monthly trend chart and a source note.

## Top 3 changes

1. Add a headline takeaway and replace the text-box wall with 3 short insight cards.
2. Simplify the matrix to one measure and use a calm, meaningful colour set; arrows on deltas.
3. Re-balance the hierarchy: KPI strip, then one hero chart; secondary visuals smaller; more space between panels; remove decorative sparklines or make them real small charts.
