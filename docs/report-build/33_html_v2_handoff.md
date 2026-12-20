# HTML v2 handoff

Job C produced a two-page stress copy, behaviour sheet, expected values and local version record. The original mock-up, tokens and model were not edited. The stress view keeps the existing 1120 by 630 layout and H4 tokens; all its figures are fictional test values. It exercises 36 months, many categories, long names, a blank, zero and a negative change. Stress geometry is illustrative and needs visual review in Edge at 100%.

Contract results:

> PASS: mock-up contract
>
> PASS: stress mock-up contract
>
> PASS: mock-up contract tests

The earlier checker tests ran 3 tests and returned OK; the theme test ran 1 test and returned OK. The checker's CLI is hard-coded to the original HTML, so the stress file was passed directly to the same `check` function with the same tokens. These checks do not establish native Power BI fidelity, text clipping, source accuracy or screenshot approval.

The current Summary has 14 visuals including four area charts, and Growth has 10. The checker counts the sparklines, so its PASS confirms the configured 16-visual limit, not a 10-visual cap on Summary. The latest two-page brief says no sparklines; the existing build includes them. This job preserved the supplied inventory for stress review. See the behaviour sheet for the closest native versions of the waterfall, diverging bars, sparkline and basket labels. Verify them in Power BI.

The HTML links, drawn SVG charts and sample subtitle are static course simplifications. A real build needs model measures, actual interaction and filter-context tests, side-by-side Power BI comparison, and a review in Edge at 100%. Year-filter effects on comparison measures are not defined in the source files, so filtered outputs are marked for query rather than assumed. The expected file records raw source numbers and unrounded arithmetic; display formats round them. The later basket export confirmed zero for the absent 2011 and 2012 segments. The slicer and card have unique IDs: `growth-country-slicer` and `growth-country-card`.

Installed versions are recorded in `versions.json`. Desktop, service and PBIR schema versions were not established. No screenshots or visual approval were produced in this job. Independent review and sign-off remain outstanding.

## Open decisions

### Model changes built, not yet deployed

- Buyers YoY %, Sales per Order YoY %, Sales Change.
- Top Country, Top Country Share of Growth, Top Category, Top Category Share of Growth.
- Products Compared, Products Declined, Top Decliner.
- Summary Subtitle, Growth Subtitle.

Sales Change also supplies product sales change. The existing Sales YoY % guard excludes products with blank current sales, including discontinued products; this conflicts with the contract's 18 declined products and top decliner. The read-only checker will expose any mismatch after deployment. Confirm the intended blank treatment before relying on those results.
### Needs query

The following paths in `expected_values.json` identify every value or visual group still requiring a query or defined filter context:

- `default.visuals.summary-basket.2011.Bike + add-on`
- `default.visuals.summary-basket.2011.Add-on only`
- `default.visuals.summary-basket.2011.displayed_share_percent.Bike only`
- `default.visuals.summary-basket.2011.displayed_share_percent.Bike + add-on`
- `default.visuals.summary-basket.2011.displayed_share_percent.Add-on only`
- `default.visuals.summary-basket.2012.Add-on only`
- `default.visuals.summary-basket.2012.displayed_share_percent.Bike only`
- `default.visuals.summary-basket.2012.displayed_share_percent.Bike + add-on`
- `default.visuals.summary-basket.2012.displayed_share_percent.Add-on only`
- `year_2012.visuals.summary-heading`
- `year_2012.visuals.summary-sales`
- `year_2012.visuals.summary-orders`
- `year_2012.visuals.summary-buyers`
- `year_2012.visuals.summary-order-value`
- `year_2012.visuals.summary-sales-spark`
- `year_2012.visuals.summary-orders-spark`
- `year_2012.visuals.summary-buyers-spark`
- `year_2012.visuals.summary-order-value-spark`
- `year_2012.visuals.summary-basket.2012.Add-on only`
- `year_2012.visuals.summary-basket.2012.displayed_share_percent.Bike only`
- `year_2012.visuals.summary-basket.2012.displayed_share_percent.Bike + add-on`
- `year_2012.visuals.summary-basket.2012.displayed_share_percent.Add-on only`
- `year_2012.visuals.growth-heading`
- `year_2012.visuals.growth-change`
- `year_2012.visuals.growth-country-card`
- `year_2012.visuals.growth-category`
- `year_2012.visuals.growth-products`
- `year_2012.visuals.growth-waterfall`
- `year_2012.visuals.growth-movers`
- `year_2013.visuals.summary-heading`
- `year_2013.visuals.summary-sales`
- `year_2013.visuals.summary-orders`
- `year_2013.visuals.summary-buyers`
- `year_2013.visuals.summary-order-value`
- `year_2013.visuals.summary-sales-spark`
- `year_2013.visuals.summary-orders-spark`
- `year_2013.visuals.summary-buyers-spark`
- `year_2013.visuals.summary-order-value-spark`
- `year_2013.visuals.growth-heading`
- `year_2013.visuals.growth-change`
- `year_2013.visuals.growth-country-card`
- `year_2013.visuals.growth-category`
- `year_2013.visuals.growth-products`
- `year_2013.visuals.growth-waterfall`
- `year_2013.visuals.growth-movers`
- `united_states.visuals.summary-heading`
- `united_states.visuals.summary-sales`
- `united_states.visuals.summary-orders`
- `united_states.visuals.summary-buyers`
- `united_states.visuals.summary-order-value`
- `united_states.visuals.summary-sales-spark`
- `united_states.visuals.summary-orders-spark`
- `united_states.visuals.summary-buyers-spark`
- `united_states.visuals.summary-order-value-spark`
- `united_states.visuals.summary-monthly`
- `united_states.visuals.summary-basket`
- `united_states.visuals.growth-heading`
- `united_states.visuals.growth-change`
- `united_states.visuals.growth-country-card`
- `united_states.visuals.growth-category`
- `united_states.visuals.growth-products`
- `united_states.visuals.growth-waterfall.rendered_state`
- `united_states.visuals.growth-movers`

## D2 layout and checks

Both pages use 16 px margins and gaps across four 260 px columns. Cards start at x=16, 292, 568 and 844, y=76, and are 116 px high. Panels start at x=16 and 568, y=208, and are 536 by 404 px. The 16 px gap replaces the earlier 12 px rule (decision 14). Chart SVG boxes and viewBoxes are 510 by 318 px. Basket bars are 56 px wide.

The contract checks grid positions, margins and gaps, reading-order tab numbers, allowed visual types and font weights, SVG sizing and card padding. Default visible-number coverage uses a per-visual display inventory in the expected values file. Business labels are rounded from their raw expected values; literal entries cover presentation ticks, years and product identifiers. Unlabeled marks and sparkline points are excluded. Edge cannot start in the sandbox. Claude will take the screenshots and review the layout. Native visuals, interactions and filter behavior remain to be verified in Power BI; the static HTML simplifies the course exercise.


## D3 results

The stress copy uses the four 260 px columns, 16 px gaps and 536 by 404 px panels. Its chart SVGs draw in 510 by 318 px viewBoxes. Fictional long names, blank, zero, negative change, 36 months and many categories remain. The Growth card context uses 9 pt muted text, right aligned and vertically centred with the value, in a two-line area.

The normal default state is checked for visible numbers in both directions. Unexpected HTML numbers and missing expected labels are reported by visual. Raw source values are rounded to the displayed format. The stress copy is checked for layout and formatting without comparing its fictional numbers to default data. Update the display-label inventory when an intentional design change changes visible labels.

> PASS: mock-up contract
>
> PASS: stress mock-up contract
>
> PASS: mock-up contract tests

Seven tests passed. The export contains 14 Summary visuals and 10 Growth visuals. Edge screenshots and visual review remain with Claude. Native rendering, interactions and filter behavior still need Power BI checks. The static SVGs and links simplify the course exercise.
