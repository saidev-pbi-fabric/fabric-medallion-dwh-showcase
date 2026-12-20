### Use Tabular Editor C# to add custom visuals to Power BI reports
Link: https://tabulareditor.com/blog/using-tabular-editor-c-scripts-to-add-custom-visuals-to-power-bi-reports | Date: 2024-09-19 | Read: OK
- Use SVG measures when you need small custom visuals in tables, matrixes, or card visuals.
- Put SVG measures in separate tables and display folders so they are not confused with model measures.
- Before running a template script, make sure its fields exist and have been validated.
- Make hidden fields visible before selecting them for a visual.
- Set the table visual’s image size to the template’s recommended height and width.
- Test the visual in different filter contexts for errors and performance.

### Reports or conversational BI? How to make the choice (Part 2)
Link: https://tabulareditor.com/blog/reports-or-conversational-bi-how-to-make-the-choice-part-2 | Date: 2025-08-25 | Read: OK
- Use reports when users need a guided view of known or recurring business questions.
- Use formatting and layout to direct attention to key figures, problems, and details.
- Use an organizational theme and style guide to keep reports consistent across pages and models.
- Set a default view when adding flexible measure or field selection.
- Consider conversational BI for ad hoc exploration when users can validate results and understand the data.
- Prepare semantic models with clear organization and documentation before using them with AI.
- Use paginated reports for multipage tabular output or exports required by a business process.

### Hidden secrets in the Power BI report metadata
Link: https://tabulareditor.com/blog/hidden-secrets-in-the-power-bi-report-metadata | Date: 2025-11-25 | Read: OK
- Avoid deploying report metadata edits of this kind to production.
- Use custom visuals such as Deneb, Python, or R when the UI lacks a formatting option you need.
- Keep in mind that report metadata can contain data points from the semantic model.
- Treat metadata editing as fragile because mistakes can break visuals or prevent them from rendering.
- Check whether a metadata technique applies to the visual type you are editing.

### Make better tables and matrixes in Power BI reports: a comprehensive guide
Link: https://tabulareditor.com/blog/make-better-tables-and-matrixes-in-power-bi-reports-a-comprehensive-guide | Date: 2026-02-24 | Read: OK
- Keep the metrics that answer the reader’s main question.
- Use data bars or color scales to highlight important metrics and variances.
- Reduce gridlines, banded rows, and borders when they compete with the data.
- Sort by the metric that matters most to the reader.
- Add a sparkline when readers need to see how a metric has changed over time.
- Use tables when readers need precise values, comparisons across dimensions, or specific rows.

### Building better line and trend charts in Power BI reports
Link: https://tabulareditor.com/blog/building-better-line-and-trend-charts-in-power-bi-reports | Date: 2026-04-14 | Read: OK
- Use line charts for time or other ordered categories, and bar charts for unordered categories.
- Choose a Y-axis range that makes meaningful differences visible and keep its labels clear.
- Avoid dual Y axes when they could suggest a relationship between measures with separate scales.
- Use monotone smoothing when a curved line should pass through plotted points without overshooting.
- Use stepped lines for values that hold until they change, such as posted prices or thresholds.
- Use columns when a line chart has very few points, such as three annual values.
- Split blended metrics into series when underlying groups may have different or opposing trends.

### Fabric Apps explained: Visualization as code in a data app dashboard
Link: https://tabulareditor.com/blog/fabric-apps-explained-visualization-as-code-in-a-data-app-dashboard | Date: 2026-06-03 | Read: OK
- Treat a data app as a code project that someone must own and maintain.
- Specify the app’s visuals, interactions, styles, and pages in code.
- Add and test interactions such as slicers and cross-filtering when users need them.
- Plan for accessibility and consistent interactions because data apps do not provide all report defaults.
- Use a data app when you need custom functionality or presentation beyond predefined reports.

### How to make agent-built dashboards behave the way users expect
Link: https://tabulareditor.com/blog/make-agent-built-dashboards-behave-the-way-users-expect | Date: 2026-11-17 | Read: OK
- Show mark details in a tooltip on hover without changing the selection.
- Keep tooltip content informational, with at most one-click actions such as drillthrough.
- Put actions that require clicking, scrolling, or filtering in a page or panel that stays open.
- Make clicking a mark select it and dim the other marks in its chart.
- Let a second click on a selected mark clear that selection.
- Make selections affect other charts on the page when users need to explore related data.
- Apply the same interaction patterns consistently across dashboards.

POSTS: 7 of 7.