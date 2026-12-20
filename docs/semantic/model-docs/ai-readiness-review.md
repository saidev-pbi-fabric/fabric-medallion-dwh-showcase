# AI Readiness Review: sm_dwh_sales

Checked on 2026-12-10 against Microsoft Learn guidance for Copilot in Power BI and Fabric data agents (sources at the end). Each line: what Learn asks, what this model does, and the fix where there is a gap. This is a practical review, not a score.

## Descriptions and naming

| Learn guidance | This model | Status |
|---|---|---|
| Set a description on tables, columns and measures | Descriptions on every table, every visible column and all 32 measures | Met |
| Put meaning, unit and exclusions first; Copilot uses the first 200 characters | All descriptions are 200 characters or less, meaning first (checked by script) | Met |
| Describe what one row of each fact table is | Sales: "One row per sales order line (gold.fact_sales)" | Met |
| Use names users recognize | Business names: Sales, Buyers, Product Line, Birth Date. Gold names kept only as source columns | Met |
| No overlapping or duplicate measures | 32 measures, one meaning each; near names (Basket Sales against Sales) say in the description when to use each | Met |
| Explicit measures; deliberate default summarization | Implicit measures off; every numeric column set to "do not summarize" | Met |
| Synonyms where they clarify business language | Sales, Sales per Order and Buyers synonym mappings are drafted in the AI setup | Apply and verify in the service |

## Model structure

| Learn guidance | This model | Status |
|---|---|---|
| Star schema with clear fact and dimension tables | One fact, three dimensions, two disconnected lookups and one disconnected chart axis (see [relationships.md](./relationships.md)) | Met |
| Explicit cardinality; the intended date relationship is active | Three active joins use TMDL defaults for many-to-one cardinality and single-direction filtering. Date filters Sales on order date. | Met |
| Separate business dates; say which date drives time questions | Only order date has a relationship. Shipping and due dates are hidden. AI instructions say time questions use the order date | Met |
| Calendar or fiscal year stated | Calendar year; no fiscal year in this data. Stated in the Date table description | Met |
| Format strings show unit and scale | Counts and amounts `#,0`, shares `0.0%`, change `+0.0%` | Met |
| Display folders organize measures | Six numbered folders (1 Base to 6 Age band) | Met |

## Prep data for AI

| Learn guidance | This model | Status |
|---|---|---|
| Q&A must be on (prerequisite) | Not checked yet | To check in the service |
| AI data schema: select the fields AI should use | Drafted in [prep_data_for_ai.md](../prep_data_for_ai.md) section B (visible fields only) | Drafted, not applied |
| AI instructions: terms, default metrics, date role; limit 10,000 characters | Drafted, 2,081 characters, section C | Drafted, not applied |
| Verified answers from reviewed report visuals, visible columns only | 5 drafted, all on visible fields, section D | Wait for the report |
| Where to author | Learn: Desktop authoring supports Import, DirectQuery and local composite models. This model is Direct Lake, so schema and instructions are set in the Power BI service, on the semantic model page | Plan updated |
| Test in Copilot, reopen the pane after each change | 15 test prompts with expected responses, section E | Ready |
| Mark "Approved for Copilot" in the model settings when ready | Not done | After testing |

## Example questions and how the model answers

| Question | Field the model should use | Expected answer |
|---|---|---|
| What were total sales in 2013? | Sales, Date[Year] | 16,344,878 |
| What is the average order value? | Sales per Order (instruction routes the term) | 1,061 all dates |
| How many new customers in 2013? | New Buyers filtered to 2013 | 12,521 |
| What is our margin? | None: instructions say margin is out of scope | Copilot should decline |
| Which market spends most per customer? | Sales per Buyer, Customer[Country] | Australia, 2,523 |

## Sources (Microsoft Learn, found by a Codex search on 2026-12-10)

- [Optimize your semantic model for Copilot](https://learn.microsoft.com/en-us/power-bi/create-reports/copilot-evaluate-data)
- [Prepare your data for AI](https://learn.microsoft.com/en-us/power-bi/create-reports/copilot-prepare-data-ai)
- [AI instructions](https://learn.microsoft.com/en-us/power-bi/create-reports/copilot-prepare-data-ai-instructions)
- [Semantic model best practices for data agent](https://learn.microsoft.com/en-us/fabric/data-science/semantic-model-best-practices)
- [TMDL overview](https://learn.microsoft.com/en-us/analysis-services/tmdl/tmdl-overview)
