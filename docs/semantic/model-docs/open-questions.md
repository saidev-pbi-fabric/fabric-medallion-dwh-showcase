# Open questions for sm_dwh_sales

## Defaults decided on 2026-12-10

- Gold Date covers whole calendar years from the first to the last dated sale. Use Month Start in ascending order for the January 2011 to December 2013 trend. Keep undated lines in all-date totals. Show Sales YoY % and Orders YoY % only when both periods are within global dated sales coverage and the current metric is present. Selections that include undated lines return blank for YoY. Sales Prior Year and Orders Prior Year can show partial values. Date shifts preserve disjoint selections and map a full February to a full February.
- Top 10 takes up to 10 buyers. Top 20% rounds down and takes at least one buyer from a populated selection. Both break sales ties by ascending customer key.
- The concentration chart uses a disconnected axis from 0% to 100% of buyers. Positive points use the Top 20% cutoff and tie rules at their own percentile.
- Buyers Prior Year and Sales per Order Prior Year follow the YoY coverage and current-value rules.
- Age is measured on the order date. Feb 29 birthdays age up on Feb 28 in non-leap years. Missing dates and ages outside 0 to 120 go to Unknown.
- Add-on buyers have a dated Accessories or Clothing purchase. A return requires later dated order activity. The return rate is 0% when a populated cohort has no returns and blank when the cohort is empty.
- Scope Age Band to Age Band Sales and Age Band Buyers visuals. Scope Basket Type to Basket Orders, Basket Sales and Basket Sales per Order visuals.
- Limit the AI schema to the five business questions. An unspecified annual comparison uses 2013 versus 2012. Average order value is sales per order. Basket size needs units or lines per order. "Sold the most" needs sales or units. Save the yearly answer with a 2011 to 2013 filter and use counts for the basket answer.
- For deployment, parameterize the OneLake binding per stage, validate TMDL and run BPA in CI, frame after gold publishes, and check referential integrity in the target stage.

## Open items

- In Phase 2, store an age band key on each gold sales line and basket type on a gold order table. Check parity before joining them to the model and replacing the specialized measures. Time the current queries first. See [performance check](../performance_check.md).
- Add-on buyers enter the cohort on different days and have unequal follow-up. Compare cohorts only after agreeing on a common follow-up window and how to handle buyers whose window extends beyond the last sale.
- The [AI setup](../prep_data_for_ai.md) needs service access and report visuals. Apply the schema, instructions, synonyms and verified answers, then check prompts in the target workspace.
- Country-based security remains a future requirement if country managers receive access.
- Synchronized gold loads regenerate surrogate keys. A persistent key map is a Phase 2 item.
