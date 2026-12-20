# Report validation: rendered page vs warehouse SQL (2026-12-13)

Report: test copy of the Sales Review report. Source of truth: SQL on the gold warehouse
(gold.fact_sales joined to gold.dim_customers). Rendered values read from the page in Edge
with scripts/06_report/48_read_rendered_states_readonly.js.

| State | Measure | SQL | Page | Result |
|---|---|---|---|---|
| 2013, all countries | Sales | 16,344,878 | $16.34M | PASS |
| 2013, all countries | Orders | 21,287 | 21,287 | PASS |
| 2013, all countries | Buyers | 17,427 | 17,427 | PASS |
| 2013, all countries | Sales per order | 767.83 | $768 | PASS |
| 2012, all countries | Sales | 5,842,231 | $5.84M | PASS |
| 2012, all countries | Orders | 3,269 | 3,269 | PASS |
| 2012, all countries | Buyers | 3,255 | 3,255 | PASS |
| 2012, all countries | Sales per order | 1,787.16 | $1,787 | PASS |
| 2013, United States | Sales | 5,244,944 | $5.24M | PASS |
| 2013, United States | Orders | 7,269 | 7,269 | PASS |
| 2013, United States | Buyers | 6,909 | 6,909 | PASS |
| 2013, United States | Sales per order | 721.55 | $722 | PASS |
| 2013, United States | Sales change vs 2012 | 5,244,944 / 1,434,639 - 1 | +265.6% | PASS |
| 2013, United States | Orders change vs 2012 | 7,269 / 865 - 1 | +740.3% | PASS |
| 2013, United States | Buyers change vs 2012 | 6,909 / 864 - 1 | +699.7% | PASS |
| 2013, United States | Sales per order change | 721.55 / 1,658.54 - 1 | -56.5% | PASS |
| 2012, all countries | Sales change vs 2011 | 5,842,231 / 7,075,088 - 1 | -17.4% | PASS |
| 2012, all countries | Orders change vs 2011 | 3,269 / 2,216 - 1 | +47.5% | PASS |
| 2012, all countries | Buyers change vs 2011 | 3,255 / 2,216 - 1 | +46.9% | PASS |
| 2012, all countries | Sales per order change | 1,787.16 / 3,192.73 - 1 | -44.0% | PASS |

Total: 20 numbers, 20 PASS. Not compared against SQL: chart marks and labels.

## Defect found by this check
1. With Year = 2012 the KPI card labels read "vs 2012" instead of "vs 2011". Cause: the label was fixed text.
   Fixed the same day with the measure 'Compare Label'; the page now reads "vs 2011" (re-read in the browser).

Note: a second suspected defect (subtitle wording with one country selected) was checked and is correct.
It reads "in United States" when one country is selected.
