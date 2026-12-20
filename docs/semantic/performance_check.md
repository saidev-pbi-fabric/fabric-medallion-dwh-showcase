# Semantic model performance check

Run these read-only DAX queries against the deployed model after the calendar and reference tables have published and the model has framed them. Use the same capacity, identity and tool for all runs. Record the first run separately, then repeat each query three times and record the median warm duration. Capture DAX and visual durations separately if using Performance Analyzer. Record row counts, date range, filters and errors. Query timings are pending.

## 36-month trend and annual growth

```dax
EVALUATE
SUMMARIZECOLUMNS (
    'Date'[Month Start],
    TREATAS ( { 2011, 2012, 2013 }, 'Date'[Year] ),
    "Keep Month", 1,
    "Sales", [Sales],
    "Orders", [Orders]
)
ORDER BY 'Date'[Month Start]

EVALUATE
SUMMARIZECOLUMNS (
    'Date'[Year],
    TREATAS ( { 2011, 2012, 2013 }, 'Date'[Year] ),
    "Sales", [Sales],
    "Sales YoY", [Sales YoY %],
    "Orders YoY", [Orders YoY %]
)
```

Run the two EVALUATE blocks separately. The trend should return 36 rows. Repeat both queries with a country filter to match a slicer interaction.

## Customer segments, basket mix and summary cards

```dax
EVALUATE
SUMMARIZECOLUMNS (
    'Age Band'[Age Band],
    "Sales", [Age Band Sales],
    "Buyers", [Age Band Buyers]
)

EVALUATE
SUMMARIZECOLUMNS (
    'Date'[Year],
    'Basket Type'[Basket Type],
    TREATAS ( { 2011, 2012, 2013 }, 'Date'[Year] ),
    "Orders", [Basket Orders],
    "Sales", [Basket Sales],
    "AOV", [Basket Sales per Order]
)

EVALUATE
ROW (
    "Age Sales", [Age Band Sales],
    "Age Buyers", [Age Band Buyers],
    "Basket Orders", [Basket Orders],
    "Basket Sales", [Basket Sales],
    "Basket AOV", [Basket Sales per Order]
)

EVALUATE
SUMMARIZECOLUMNS (
    Customer[Country],
    "New Buyers", [New Buyers],
    "Repeat Buyers", [Repeat Buyers],
    "Top 20% Share", [Top 20% Buyers Sales %],
    "Add-on Return Rate", [Add-on Return Rate]
)
```

Run each block separately. Time the cards without either lookup filter to check the unfiltered paths. Then time the actual slicer interactions in the report and verify that each lookup filters only its assigned visuals. Use the duration from the matching visual and filter selection for any later comparison with gold attributes.

See [Power BI Performance Analyzer](https://learn.microsoft.com/power-bi/create-reports/performance-analyzer).
