# Persona review, round 3

## a. First impression and tasks

**First 10 seconds.** This screen seems to show which bike add-ons sell together and whether those buyers return. I looked first at the large coloured flow chart. The first screenshot caught the chart and counters while they were still moving.

**Task A.** Helmets are the most common Touring add-on: 885 of 2,154 Touring orders, or 41.1%. I clicked the Touring to Helmets ribbon and read the detail, then used Grid to compare the Touring column. That is three actions: select the ribbon, open Grid, compare the column. I did not time the task, so I cannot give seconds. The grid comparison was completed during the later click check.

**Task B.** For 2013 first-time buyers across all countries, 3 of 102 with enough follow-up returned within 90 days, or 2.9%. I would treat this as a small, historical sample, not a prediction for all Mountain bike buyers. I trust the arithmetic more after reading the explanation, but I would want the first-order group and data cutoff stated closer to the headline.

**Task C.** From the screen: 189 is all first-time buyers in the Mountain and Helmets group; 102 had a full 90 days of follow-up; 3 of those 102 came back within 90 days. The remaining 87 are "Too recent to judge": their first order was too close to the data end for a full 90-day observation, so they are excluded from this rate. The screen says the data ends on 2014-01-28.

**Task D.** I looked around the title, filters, chart and return panel for save, export, share or an action to follow up. I found none on the page. The figures could inform a merchandising decision, but the screen offers no direct action.

**Click check.** I selected ribbons, changed 90 days to 30 and back, hid and reopened the explanation, switched to Grid and clicked Touring plus Bottles and Cages. The detail changed to that pair. Both motion settings reached the same readable result. With motion on, the initial screenshot showed an incomplete chart and intermediate counters. Both settings were clear after settling; I did not capture the initial reduced-motion state, so I cannot compare their first-render clarity. This was not a timed usability study.

## b. Ranked problems

1. **High | Add-on totals in Flow.** "Orders with this bike" sits over 3,152 Helmets orders while the selected Touring pair shows 885. I could read 3,152 as the Touring count. Change the heading to "Orders with any bike type" and show the selected pair count beside the ribbon.
2. **High | Return headline and explanation.** "First-time buyers in this group" does not explicitly say the bike and helmet were together in their first order. Change it to "Buyers whose first order included a Mountain bike and helmet" for this selection, and keep the eligibility count alongside it.
3. **High | First render.** The first capture showed a blank middle of the flow and changing values, including an intermediate buyer count. A new user can take a moving number as final. Show settled numbers and the chart immediately, or clearly mark the panel as loading until both are ready.
4. **Medium | Full history and windowed returns.** The nearby counts 3 and 19 look contradictory until I infer different periods. Rename "Came back" to "Returned by 2014-01-28, any time after the first order" and place a brief distinction next to the 90-day figure.
5. **Medium | Flow chart.** Ribbons cross and require visual tracing to compare add-ons. Grid makes Touring's largest share much easier to find. Make Grid the initial view, or add a ranked list of pair counts. The simpler choice is Grid first.
6. **Medium | Too recent to judge.** The phrase could mean the transaction is suspect. Replace it with "87 buyers had less than 90 days of follow-up and are excluded from this rate."
7. **Medium | Save and share.** I found no way to take the selected result into a meeting. Add a clearly labelled "Export results" action that includes filters, counts and the data cutoff.
8. **Low | Grid percentages.** The grid shows shares without stating the denominator beside the table. Add "Share of orders for each bike type that include this add-on."

## c. What worked well

- The 3 of 102 line makes the rate's numerator and denominator visible.
- The grid's outline and check mark make the selected cell easy to identify.
- The explanation describes follow-up and the data cutoff in plain terms.

## d. Number check

After the tasks, I ran the app's data.ts calculation against snapshot.json for 2013 and all countries. The snapshot contains aggregated rows, not individual order dates.

| Screen value | App calculation from snapshot | Result |
| --- | --- | --- |
| Touring plus Helmets orders: 885 | 885 | Match |
| Touring orders: 2,154 | 2,154 | Match |
| Mountain plus Helmets orders: 924 | 924 | Match |
| Mountain orders: 3,470 | 3,470 | Match |
| Mountain plus Helmets first-time buyers: 189 | 189 | Match |
| Eligible at 90 days: 102 | 102 | Match |
| Returned within 90 days: 3 | 3 | Match |
| 90-day rate: 2.9% | 3 / 102, rounded to 2.9% | Match |

At 30 days the snapshot gives 0 returns among 189 eligible buyers; full history gives 19 returns. This is consistent with all 19 later orders occurring after day 30, and the aggregate shows 1 eligible return at 60 days and 3 at 90 days. The snapshot has no individual first and later order dates, so it cannot independently prove the timing rule was applied to each buyer. The app sums the precomputed counts; it does not recompute dates.

The requested agent-skills code-review-and-quality skill was not found in the available skill directories, so that skill was skipped. The impeccable detector reported a small heading scale and a skipped heading level; its generic font warning did not establish a persona problem. The browser overlay was skipped because the brief limits browsing to the local file.

## e. Fix first

1. Clarify that Flow add-on totals cover all bike types and show the selected pair count.
2. State that the selected bike and add-on were in the buyer's first order.
3. Keep the first screen in a clear loading state until its chart and counts settle.
4. Label full history with its cutoff and contrast it with the selected return window.
5. Show Grid first so the largest add-on share is easier to compare.

