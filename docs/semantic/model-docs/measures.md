# Measures: sm_dwh_sales

Grouped by the model's display folders. Every measure lives on the Sales table. Each entry gives the purpose first, then how it works, then the exact DAX from the model. "Tested" means the value matched a SQL query on the warehouse (tests/06_semantic/test_measures_readonly.py, 28 checks).

## Contents

- 1 Base: Sales, Orders, Sales Lines, Buyers, Units, Products Sold
- 2 Ratios: Sales per Order, Sales per Buyer, Lines per Order, Sales Share
- 3 Time: Sales Prior Year, Sales YoY %, Orders Prior Year, Orders YoY %, Buyers Prior Year, Sales per Order Prior Year
- 4 Customers: Repeat Buyers, One-Order Buyers, Repeat Buyer Sales, Repeat Buyer Sales %, New Buyers, Add-on Buyers, Add-on Buyers Returned, Add-on Return Rate, Top 20% Buyers Sales %, Top 10 Buyers Sales %, Cumulative Sales Share by Buyer Rank
- 5 Basket: Basket Orders, Basket Sales, Basket Sales per Order
- 6 Age band: Age Band Sales, Age Band Buyers

## 1 Base

### Sales

Total sales amount of the lines in the current selection.

- Sums `Sales[sales_amount]`. On every line the amount equals quantity times price (checked in gold: 0 lines differ).
- Returns blank, not 0, when no line is in the selection.
- Amounts have no currency in the source.
- Format: `#,0`
- Model description: Total sales amount. Amounts have no currency in the source.

```dax
Sales =
SUM ( Sales[sales_amount] )
```

### Orders

Number of distinct orders in the current selection.

- Distinct count of `Sales[order_number]`.
- Not additive: an order with a bike and a helmet counts once under Bikes and once under Accessories, but once in the total.
- Format: `#,0`
- Model description: Number of distinct orders.

```dax
Orders =
DISTINCTCOUNT ( Sales[Order Number] )
```

### Sales Lines

Number of sales order lines in the current selection.

- Counts rows of Sales. Additive across any grouping.
- Format: `#,0`
- Model description: Number of sales order lines.

```dax
Sales Lines =
COUNTROWS ( Sales )
```

### Buyers

Number of distinct customers who bought in the current selection.

- Distinct count of `Sales[customer_key]`. Not additive across groups or periods.
- Format: `#,0`
- Model description: Number of distinct customers who bought.

```dax
Buyers =
DISTINCTCOUNT ( Sales[customer_key] )
```

### Units

Number of units sold.

- Sums `Sales[quantity]`. Named Units because the service rejects a measure with the same name as the column `quantity`.
- Format: `#,0`
- Model description: Units sold.

```dax
Units =
SUM ( Sales[quantity] )
```

### Products Sold

Number of distinct products that sold in the current selection.

- Distinct count of `Sales[product_key]`.
- Format: `#,0`
- Model description: Number of distinct products sold.

```dax
Products Sold =
DISTINCTCOUNT ( Sales[product_key] )
```

## 2 Ratios

### Sales per Order

Average sales amount per order (average order value).

- Depends on [Sales] and [Orders]. DIVIDE returns blank when there are no orders.
- Falls from 3,193 (2011) to 768 (2013) because of cheaper bike models and small add-on orders, not because prices fell.
- Format: `#,0`
- Model description: Sales divided by orders.

```dax
Sales per Order =
DIVIDE ( [Sales], [Orders] )
```

### Sales per Buyer

Average sales amount per buyer in the current selection.

- Depends on [Sales] and [Buyers]. Blank when there are no buyers.
- Format: `#,0`
- Model description: Sales divided by buyers.

```dax
Sales per Buyer =
DIVIDE ( [Sales], [Buyers] )
```

### Lines per Order

Average number of lines per order.

- Depends on [Sales Lines] and [Orders].
- Format: `0.00`
- Model description: Sales lines divided by orders.

```dax
Lines per Order =
DIVIDE ( [Sales Lines], [Orders] )
```

### Sales Share

Share of sales of the current product or customer group against all products and customers, inside the same dates. Basket and age band filters do not change it.

- REMOVEFILTERS on Product and Customer clears those filters for the denominator only. Date filters stay, so the share is within the selected period.
- Lookup tables (Age Band, Basket Type) have no relationship, so they do not change this measure.
- Format: `0.0%`
- Model description: Sales divided by sales across all customers and products in the selected dates. Basket and age band filters do not affect the share.

```dax
Sales Share =
DIVIDE ( [Sales], CALCULATE ( [Sales], REMOVEFILTERS ( Product ), REMOVEFILTERS ( Customer ) ) )
```

## 3 Time

### Sales Prior Year

Sales on the selected dates shifted one year back.

- Shifts each selected day, preserves gaps and maps a full February to a full February. Replaces the current Date filters with the shifted dates.
- Can show partial prior-year sales, such as the three dated sales days in 2010 when 2011 is selected.
- Format: `#,0`
- Model description: Sales for the selected calendar dates shifted back one year. Partial periods can have values.

```dax
Sales Prior Year =
VAR SelectedDates = FILTER ( VALUES ( 'Date'[Date] ), NOT ISBLANK ( 'Date'[Date] ) )
VAR ShiftedDates =
    UNION (
        SELECTCOLUMNS ( SelectedDates, "@PriorDate", EDATE ( 'Date'[Date], -12 ) ),
        SELECTCOLUMNS (
            FILTER (
                SelectedDates,
                VAR CurrentDay = 'Date'[Date]
                RETURN
                    IF (
                        MONTH ( CurrentDay ) = 2 && DAY ( CurrentDay ) = 28
                            && DAY ( EOMONTH ( CurrentDay, 0 ) ) = 28
                            && DAY ( EOMONTH ( CurrentDay, -12 ) ) = 29,
                        VAR MonthStart = DATE ( YEAR ( CurrentDay ), 2, 1 )
                        RETURN COUNTROWS ( FILTER ( SelectedDates, 'Date'[Date] >= MonthStart && 'Date'[Date] <= CurrentDay ) ) = 28,
                        FALSE ()
                    )
            ),
            "@PriorDate", EOMONTH ( 'Date'[Date], -12 )
        )
    )
RETURN
    CALCULATE ( [Sales], REMOVEFILTERS ( 'Date' ), TREATAS ( ShiftedDates, 'Date'[Date] ) )
```

### Sales YoY %

Sales change relative to the prior-year period.

- Both periods must be within the global range from first to last dated sale. An undated selection, a blank current value or an absent or zero prior value returns blank.
- Full calendar years 2010, 2011 and 2014 return blank for YoY on this dataset.
- Format: `+0.0%;-0.0%;0.0%`
- Model description: Sales change from the prior year. Blank if either period extends beyond dated sales coverage or current sales is blank.

```dax
Sales YoY % =
VAR CurrentValue = [Sales]
VAR FirstSelected = MIN ( 'Date'[Date] )
VAR LastSelected = MAX ( 'Date'[Date] )
VAR IncludesUndated = CONTAINS ( VALUES ( 'Date'[Date] ), 'Date'[Date], BLANK () )
VAR FirstSale = CALCULATE ( MIN ( Sales[order_date] ), REMOVEFILTERS () )
VAR LastSale = CALCULATE ( MAX ( Sales[order_date] ), REMOVEFILTERS () )
RETURN
    IF (
        NOT ISBLANK ( CurrentValue ) && NOT ISBLANK ( FirstSelected ) && NOT ISBLANK ( FirstSale )
            && NOT IncludesUndated && EDATE ( FirstSelected, -12 ) >= FirstSale && LastSelected <= LastSale,
        VAR PriorValue = [Sales Prior Year]
        RETURN DIVIDE ( CurrentValue - PriorValue, PriorValue )
    )
```

### Orders Prior Year

Distinct orders on the selected dates shifted one year back.

- Uses the same date shift as [Sales Prior Year].
- Format: `#,0`
- Model description: Orders for the selected calendar dates shifted back one year. Partial periods can have values.

```dax
Orders Prior Year =
VAR SelectedDates = FILTER ( VALUES ( 'Date'[Date] ), NOT ISBLANK ( 'Date'[Date] ) )
VAR ShiftedDates =
    UNION (
        SELECTCOLUMNS ( SelectedDates, "@PriorDate", EDATE ( 'Date'[Date], -12 ) ),
        SELECTCOLUMNS (
            FILTER (
                SelectedDates,
                VAR CurrentDay = 'Date'[Date]
                RETURN
                    IF (
                        MONTH ( CurrentDay ) = 2 && DAY ( CurrentDay ) = 28
                            && DAY ( EOMONTH ( CurrentDay, 0 ) ) = 28
                            && DAY ( EOMONTH ( CurrentDay, -12 ) ) = 29,
                        VAR MonthStart = DATE ( YEAR ( CurrentDay ), 2, 1 )
                        RETURN COUNTROWS ( FILTER ( SelectedDates, 'Date'[Date] >= MonthStart && 'Date'[Date] <= CurrentDay ) ) = 28,
                        FALSE ()
                    )
            ),
            "@PriorDate", EOMONTH ( 'Date'[Date], -12 )
        )
    )
RETURN
    CALCULATE ( [Orders], REMOVEFILTERS ( 'Date' ), TREATAS ( ShiftedDates, 'Date'[Date] ) )
```

### Orders YoY %

Change in distinct orders relative to the prior-year period.

- Uses the same coverage and blank rules as [Sales YoY %].
- Format: `+0.0%;-0.0%;0.0%`
- Model description: Orders change from the prior year. Blank if either period extends beyond dated sales coverage or current orders is blank.

```dax
Orders YoY % =
VAR CurrentValue = [Orders]
VAR FirstSelected = MIN ( 'Date'[Date] )
VAR LastSelected = MAX ( 'Date'[Date] )
VAR IncludesUndated = CONTAINS ( VALUES ( 'Date'[Date] ), 'Date'[Date], BLANK () )
VAR FirstSale = CALCULATE ( MIN ( Sales[order_date] ), REMOVEFILTERS () )
VAR LastSale = CALCULATE ( MAX ( Sales[order_date] ), REMOVEFILTERS () )
RETURN
    IF (
        NOT ISBLANK ( CurrentValue ) && NOT ISBLANK ( FirstSelected ) && NOT ISBLANK ( FirstSale )
            && NOT IncludesUndated && EDATE ( FirstSelected, -12 ) >= FirstSale && LastSelected <= LastSale,
        VAR PriorValue = [Orders Prior Year]
        RETURN DIVIDE ( CurrentValue - PriorValue, PriorValue )
    )
```

### Buyers Prior Year

Number of distinct buyers on the selected dates shifted one year back.

- Shifts each selected date, preserves gaps and maps a full February to a full February. Replaces only the Date filters.
- Returns blank if either period falls outside global dated sales coverage, the selection includes undated sales, or either period has no buyers in the current slice.
- Format: `#,0`
- Model description: Distinct buyers on the selected dates shifted back one year. Blank if either period is outside dated sales coverage or current buyers is blank.

```dax
Buyers Prior Year =
VAR FirstSelected = MIN ( 'Date'[Date] )
VAR LastSelected = MAX ( 'Date'[Date] )
VAR IncludesUndated = CONTAINS ( VALUES ( 'Date'[Date] ), 'Date'[Date], BLANK () )
VAR FirstSale = CALCULATE ( MIN ( Sales[order_date] ), REMOVEFILTERS () )
VAR LastSale = CALCULATE ( MAX ( Sales[order_date] ), REMOVEFILTERS () )
RETURN
    IF (
        NOT ISBLANK ( [Buyers] ) && NOT ISBLANK ( FirstSelected ) && NOT ISBLANK ( FirstSale )
            && NOT IncludesUndated && EDATE ( FirstSelected, -12 ) >= FirstSale && LastSelected <= LastSale,
        VAR SelectedDates = VALUES ( 'Date'[Date] )
        VAR ShiftedDates =
            UNION (
                SELECTCOLUMNS ( SelectedDates, "@PriorDate", EDATE ( 'Date'[Date], -12 ) ),
                SELECTCOLUMNS (
                    FILTER (
                        SelectedDates,
                        VAR CurrentDay = 'Date'[Date]
                        RETURN
                            IF (
                                MONTH ( CurrentDay ) = 2 && DAY ( CurrentDay ) = 28
                                    && DAY ( EOMONTH ( CurrentDay, 0 ) ) = 28
                                    && DAY ( EOMONTH ( CurrentDay, -12 ) ) = 29,
                                VAR MonthStart = DATE ( YEAR ( CurrentDay ), 2, 1 )
                                RETURN COUNTROWS ( FILTER ( SelectedDates, 'Date'[Date] >= MonthStart && 'Date'[Date] <= CurrentDay ) ) = 28,
                                FALSE ()
                            )
                    ),
                    "@PriorDate", EOMONTH ( 'Date'[Date], -12 )
                )
            )
        RETURN
            CALCULATE ( [Buyers], REMOVEFILTERS ( 'Date' ), TREATAS ( ShiftedDates, 'Date'[Date] ) )
    )
```

### Sales per Order Prior Year

Average sales per order on the selected dates shifted one year back.

- Divides [Sales Prior Year] by [Orders Prior Year]. Both use the same date shift and keep the other filters.
- Returns blank if either period falls outside global dated sales coverage, the selection includes undated sales, current sales per order is blank, or the prior period has no orders.
- Format: `#,0`
- Model description: Average sales per order on the selected dates shifted back one year. Blank if either period is outside dated sales coverage or current sales per order is blank.

```dax
Sales per Order Prior Year =
VAR FirstSelected = MIN ( 'Date'[Date] )
VAR LastSelected = MAX ( 'Date'[Date] )
VAR IncludesUndated = CONTAINS ( VALUES ( 'Date'[Date] ), 'Date'[Date], BLANK () )
VAR FirstSale = CALCULATE ( MIN ( Sales[order_date] ), REMOVEFILTERS () )
VAR LastSale = CALCULATE ( MAX ( Sales[order_date] ), REMOVEFILTERS () )
RETURN
    IF (
        NOT ISBLANK ( [Sales per Order] ) && NOT ISBLANK ( FirstSelected ) && NOT ISBLANK ( FirstSale )
            && NOT IncludesUndated && EDATE ( FirstSelected, -12 ) >= FirstSale && LastSelected <= LastSale,
        DIVIDE ( [Sales Prior Year], [Orders Prior Year] )
    )
```

## 4 Customers

### Repeat Buyers

Number of buyers in the current selection who placed 2 or more orders over their full history.

- Takes the buyers in the current selection, then counts each buyer's orders with REMOVEFILTERS on Date, Product and Customer. The buyer itself stays filtered through context transition on `Sales[customer_key]`.
- So a buyer who bought once in 2012 and once in 2013 is a repeat buyer in both years.
- All dates: 6,865 (tested).
- Format: `#,0`
- Model description: Buyers in the current selection with 2 or more orders over their full history (all dates, all products).

```dax
Repeat Buyers =
VAR RepeatCustomers =
    FILTER (
        VALUES ( Sales[customer_key] ),
        CALCULATE ( [Orders], REMOVEFILTERS ( 'Date' ), REMOVEFILTERS ( Product ), REMOVEFILTERS ( Customer ) ) >= 2
    )
RETURN
    COUNTROWS ( RepeatCustomers )
```

### One-Order Buyers

Number of buyers in the current selection with exactly one order over their full history.

- [Buyers] minus [Repeat Buyers]. All dates: 11,619 (tested).
- Format: `#,0`
- Model description: Buyers in the current selection with exactly 1 order over their full history.

```dax
One-Order Buyers =
[Buyers] - [Repeat Buyers]
```

### Repeat Buyer Sales

Sales in the current selection that come from repeat buyers.

- Uses the same repeat-buyer list as [Repeat Buyers] as a filter on [Sales]. The current selection still applies to the sales.
- Format: `#,0`
- Model description: Sales from repeat buyers (2 or more orders over their full history).

```dax
Repeat Buyer Sales =
VAR RepeatCustomers =
    FILTER (
        VALUES ( Sales[customer_key] ),
        CALCULATE ( [Orders], REMOVEFILTERS ( 'Date' ), REMOVEFILTERS ( Product ), REMOVEFILTERS ( Customer ) ) >= 2
    )
RETURN
    CALCULATE ( [Sales], RepeatCustomers )
```

### Repeat Buyer Sales %

Share of sales that comes from repeat buyers.

- Depends on [Repeat Buyer Sales] and [Sales]. All dates: 77.0% (tested).
- Format: `0.0%`
- Model description: Share of sales from repeat buyers.

```dax
Repeat Buyer Sales % =
DIVIDE ( [Repeat Buyer Sales], [Sales] )
```

### New Buyers

Buyers with activity in the current selection whose first dated order falls within the selected dates.

- For each buyer in the selection, finds the first order date over the full history (REMOVEFILTERS on Date, Product and Customer), then keeps buyers whose first order date is in the set of selected dates (CONTAINS), so a selection with gaps (January and March) works.
- Uses order dates, not the CRM create date, because the create dates fall after all sales.
- 2 buyers have only undated lines, so they are never new buyers. 2013: 12,521; January plus March 2013: 1,489 (both tested).
- Format: `#,0`
- Model description: Buyers with activity in the current selection whose first dated order across all products falls within the selected dates.

```dax
New Buyers =
VAR SelectedDates = VALUES ( 'Date'[Date] )
VAR FirstOrders =
    ADDCOLUMNS (
        VALUES ( Sales[customer_key] ),
        "@FirstOrder",
            CALCULATE ( MIN ( Sales[order_date] ), REMOVEFILTERS ( 'Date' ), REMOVEFILTERS ( Product ), REMOVEFILTERS ( Customer ) )
    )
RETURN
    COUNTROWS (
        FILTER ( FirstOrders, NOT ISBLANK ( [@FirstOrder] ) && CONTAINS ( SelectedDates, 'Date'[Date], [@FirstOrder] ) )
    )
```

### Add-on Buyers

Buyers in the selection with a dated Accessories or Clothing purchase over their full history.

- The current filters define the visible buyers. The first add-on date uses all their dated orders.
- Format: `#,0`
- Model description: Buyers in the current selection who bought an accessory or clothing item at any time (full history, dated lines).

```dax
Add-on Buyers =
VAR BuyerFirstAddon =
    ADDCOLUMNS (
        VALUES ( Sales[customer_key] ),
        "@FirstAddon",
            CALCULATE ( MIN ( Sales[order_date] ), REMOVEFILTERS ( 'Date' ), REMOVEFILTERS ( Product ), REMOVEFILTERS ( Customer ), Product[Category] IN { "Accessories", "Clothing" } )
    )
RETURN
    COUNTROWS ( FILTER ( BuyerFirstAddon, NOT ISBLANK ( [@FirstAddon] ) ) )
```

### Add-on Buyers Returned

Add-on buyers with later dated order activity.

- A buyer counts if their last order date is strictly later than their first add-on purchase date. Same-day activity is excluded.
- Format: `#,0`
- Model description: Add-on buyers with dated order activity strictly after their first dated add-on purchase. Activity on the same day is excluded.

```dax
Add-on Buyers Returned =
VAR BuyerDates =
    ADDCOLUMNS (
        VALUES ( Sales[customer_key] ),
        "@FirstAddon",
            CALCULATE ( MIN ( Sales[order_date] ), REMOVEFILTERS ( 'Date' ), REMOVEFILTERS ( Product ), REMOVEFILTERS ( Customer ), Product[Category] IN { "Accessories", "Clothing" } ),
        "@LastOrder",
            CALCULATE ( MAX ( Sales[order_date] ), REMOVEFILTERS ( 'Date' ), REMOVEFILTERS ( Product ), REMOVEFILTERS ( Customer ) )
    )
RETURN
    COUNTROWS ( FILTER ( BuyerDates, NOT ISBLANK ( [@FirstAddon] ) && [@LastOrder] > [@FirstAddon] ) )
```

### Add-on Return Rate

Share of add-on buyers with later dated order activity.

- Returns zero for a populated cohort with no returns and blank for an empty cohort.
- Follow-up varies with the date of the first qualifying purchase. Use a common follow-up window to compare cohorts.
- Format: `0.0%`
- Model description: Share of add-on buyers with later dated order activity. Zero for a populated cohort with no returns, blank for an empty cohort. Follow-up varies by buyer.

```dax
Add-on Return Rate =
DIVIDE ( COALESCE ( [Add-on Buyers Returned], 0 ), [Add-on Buyers] )
```

### Top 20% Buyers Sales %

Sales share of the top 20% of buyers in the current selection.

- Rounds the buyer count down, with a minimum of one when buyers are present. Ranks by sales descending, then customer key ascending.
- Format: `0.0%`
- Model description: Sales share of the top 20% of buyers, rounded down with a minimum of one in a populated selection. Ties use ascending customer key.

```dax
Top 20% Buyers Sales % =
VAR BuyerSales = ADDCOLUMNS ( VALUES ( Sales[customer_key] ), "@Sales", [Sales] )
VAR TopN20 = MAX ( 1, INT ( COUNTROWS ( BuyerSales ) * 0.2 ) )
VAR TopBuyers = TOPN ( TopN20, BuyerSales, [@Sales], DESC, Sales[customer_key], ASC )
RETURN
    DIVIDE ( SUMX ( TopBuyers, [@Sales] ), [Sales] )
```

### Top 10 Buyers Sales %

Sales share of up to 10 buyers in the current selection.

- Ranks by sales descending, then customer key ascending.
- Format: `0.00%`
- Model description: Sales share of up to 10 buyers ranked by sales. Ties use ascending customer key.

```dax
Top 10 Buyers Sales % =
VAR BuyerSales = ADDCOLUMNS ( VALUES ( Sales[customer_key] ), "@Sales", [Sales] )
VAR TopBuyers = TOPN ( 10, BuyerSales, [@Sales], DESC, Sales[customer_key], ASC )
RETURN
    DIVIDE ( SUMX ( TopBuyers, [@Sales] ), [Sales] )
```

### Cumulative Sales Share by Buyer Rank

Share of selected sales from the top buyers through the selected rank percent.

- Use `Buyer Rank[Buyer Rank Percent]` as the line chart X-axis and this measure as Y. The axis table is disconnected. Date, Product and Customer filters define the buyers and their sales.
- Ranks by sales descending, then customer key ascending. Positive percentiles round down to a whole buyer with a minimum of one. The 20% point matches [Top 20% Buyers Sales %].
- Returns 0% at rank 0% and 100% at rank 100%. Returns blank without one rank percent, any buyers, or nonzero sales.
- Format: `0.0%`
- Model description: Cumulative share of selected sales at one Buyer Rank Percent. Ranks by sales descending, then customer key ascending. Blank for no buyers or no single rank percent.

```dax
Cumulative Sales Share by Buyer Rank =
VAR RankPercent = SELECTEDVALUE ( 'Buyer Rank'[Buyer Rank Percent] )
VAR BuyerCount = [Buyers]
VAR TotalSales = [Sales]
RETURN
    IF (
        NOT ISBLANK ( RankPercent ) && BuyerCount > 0 && TotalSales <> 0,
        SWITCH (
            RankPercent,
            0, 0.0,
            100, 1.0,
            VAR BuyerSales = ADDCOLUMNS ( VALUES ( Sales[customer_key] ), "@Sales", [Sales] )
            VAR BuyerCutoff = MAX ( 1, QUOTIENT ( BuyerCount * RankPercent, 100 ) )
            VAR TopBuyers = TOPN ( BuyerCutoff, BuyerSales, [@Sales], DESC, Sales[customer_key], ASC )
            RETURN DIVIDE ( SUMX ( TopBuyers, [@Sales] ), TotalSales )
        )
    )
```

## 5 Basket

### Basket Orders

Number of orders whose basket type is among the Basket Type rows in the current filter.

- Use it with `Basket Type[Basket Type]` on an axis, legend or slicer. Several types can be selected; with no basket filter it returns all orders.
- For each order it checks all its lines, over all dates and products, for a bike and for any non-bike line, then keeps orders whose pair of flags is in the selected types (CONTAINS).
- 2013: Bike only 1,205; Bike + add-on 8,501; Add-on only 11,581; Bike only plus Bike + add-on 9,706 (all tested).
- Format: `#,0`
- Model description: Orders whose basket type is among the selected Basket Type rows. The type uses all lines of the order (all dates, all products). With no basket filter, all orders.

```dax
Basket Orders =
IF (
    NOT ISFILTERED ( 'Basket Type' ),
    [Orders],
        VAR SelectedTypes = SUMMARIZE ( 'Basket Type', 'Basket Type'[Has Bike], 'Basket Type'[Has Add-on] )
        VAR OrderTypes =
            ADDCOLUMNS (
                VALUES ( Sales[Order Number] ),
                "@HasBike",
                    CALCULATE ( NOT ISEMPTY ( Sales ), REMOVEFILTERS ( 'Date' ), REMOVEFILTERS ( Product ), REMOVEFILTERS ( Customer ), Product[Category] = "Bikes" ),
                "@HasAddon",
                    CALCULATE ( NOT ISEMPTY ( Sales ), REMOVEFILTERS ( 'Date' ), REMOVEFILTERS ( Product ), REMOVEFILTERS ( Customer ), Product[Category] <> "Bikes" )
            )
        RETURN
            COUNTROWS (
                FILTER ( OrderTypes, CONTAINS ( SelectedTypes, 'Basket Type'[Has Bike], [@HasBike], 'Basket Type'[Has Add-on], [@HasAddon] ) )
            )
)
```

### Basket Sales

Sales of orders whose basket type is among the selected Basket Type rows.

- Uses the same order flags as [Basket Orders]. With no basket filter, returns [Sales]. Sales count only the lines inside the current selection, so each line counts in its own year and year totals match [Sales].
- Format: `#,0`
- Model description: Sales of orders whose basket type is among the selected Basket Type rows, counting only lines inside the current selection. With no basket filter, equals Sales.

```dax
Basket Sales =
IF (
    NOT ISFILTERED ( 'Basket Type' ),
    [Sales],
        VAR SelectedTypes = SUMMARIZE ( 'Basket Type', 'Basket Type'[Has Bike], 'Basket Type'[Has Add-on] )
        VAR OrderTypes =
            ADDCOLUMNS (
                VALUES ( Sales[Order Number] ),
                "@HasBike",
                    CALCULATE ( NOT ISEMPTY ( Sales ), REMOVEFILTERS ( 'Date' ), REMOVEFILTERS ( Product ), REMOVEFILTERS ( Customer ), Product[Category] = "Bikes" ),
                "@HasAddon",
                    CALCULATE ( NOT ISEMPTY ( Sales ), REMOVEFILTERS ( 'Date' ), REMOVEFILTERS ( Product ), REMOVEFILTERS ( Customer ), Product[Category] <> "Bikes" )
            )
        RETURN
            SUMX (
                FILTER ( OrderTypes, CONTAINS ( SelectedTypes, 'Basket Type'[Has Bike], [@HasBike], 'Basket Type'[Has Add-on], [@HasAddon] ) ),
                CALCULATE ( [Sales] )
            )
)
```

### Basket Sales per Order

Average sales per order for the selected basket types.

- Depends on [Basket Sales] and [Basket Orders]. 2013 add-on-only orders average about 51.
- Format: `#,0`
- Model description: Basket Sales divided by Basket Orders.

```dax
Basket Sales per Order =
DIVIDE ( [Basket Sales], [Basket Orders] )
```

## 6 Age band

### Age Band Sales

Sales of lines whose age band is among the Age Band rows in the current filter, using the customer's age on the order date.

- Use it with `Age Band[Age Band]` on an axis or slicer. Several bands can be selected; with no band filter it returns all sales.
- Iterates the sales lines, computes age in whole years from the birth date to the order date, and keeps a line if a selected band holds that age.
- Feb 29 birthdays age up on Feb 28 in non-leap years. Missing dates and ages outside 0 to 120 go to Unknown.
- Format: `#,0`
- Model description: Sales of lines whose age band (customer age in whole years on the order date) is among the selected Age Band rows. Missing dates or ages outside 0 to 120 go to Unknown.

```dax
Age Band Sales =
IF (
    NOT ISFILTERED ( 'Age Band' ),
    [Sales],
        VAR SelectedBands = FILTER ( 'Age Band', NOT ISBLANK ( 'Age Band'[Min Age] ) )
        VAR UnknownSelected = "Unknown" IN VALUES ( 'Age Band'[Age Band] )
        VAR LinesInBands =
            FILTER (
                Sales,
                VAR BirthDate = RELATED ( Customer[Birth Date] )
                VAR OrderDate = Sales[order_date]
                VAR Age =
                    IF (
                        NOT ISBLANK ( BirthDate ) && NOT ISBLANK ( OrderDate ),
                        VAR YearDifference = YEAR ( OrderDate ) - YEAR ( BirthDate )
                        VAR Anniversary = EDATE ( BirthDate, 12 * YearDifference )
                        RETURN YearDifference - IF ( Anniversary > OrderDate, 1, 0 )
                    )
                RETURN
                    IF (
                        ISBLANK ( Age ) || Age < 0 || Age > 120,
                        UnknownSelected,
                        NOT ISEMPTY ( FILTER ( SelectedBands, Age >= 'Age Band'[Min Age] && Age <= 'Age Band'[Max Age] ) )
                    )
            )
        RETURN
            SUMX ( LinesInBands, Sales[sales_amount] )
)
```

### Age Band Buyers

Number of distinct buyers with at least one line in the selected age bands.

- Uses the same line filter as [Age Band Sales]. With no band filter, returns [Buyers]. A buyer whose orders span two bands counts in each band, so bands do not add up to [Buyers]; a multi-band selection counts each buyer once.
- Format: `#,0`
- Model description: Distinct buyers with at least one line in the selected age bands. A buyer whose orders span two bands counts once per band, and once in a multi-band total.

```dax
Age Band Buyers =
IF (
    NOT ISFILTERED ( 'Age Band' ),
    [Buyers],
        VAR SelectedBands = FILTER ( 'Age Band', NOT ISBLANK ( 'Age Band'[Min Age] ) )
        VAR UnknownSelected = "Unknown" IN VALUES ( 'Age Band'[Age Band] )
        VAR LinesInBands =
            FILTER (
                Sales,
                VAR BirthDate = RELATED ( Customer[Birth Date] )
                VAR OrderDate = Sales[order_date]
                VAR Age =
                    IF (
                        NOT ISBLANK ( BirthDate ) && NOT ISBLANK ( OrderDate ),
                        VAR YearDifference = YEAR ( OrderDate ) - YEAR ( BirthDate )
                        VAR Anniversary = EDATE ( BirthDate, 12 * YearDifference )
                        RETURN YearDifference - IF ( Anniversary > OrderDate, 1, 0 )
                    )
                RETURN
                    IF (
                        ISBLANK ( Age ) || Age < 0 || Age > 120,
                        UnknownSelected,
                        NOT ISEMPTY ( FILTER ( SelectedBands, Age >= 'Age Band'[Min Age] && Age <= 'Age Band'[Max Age] ) )
                    )
            )
        RETURN
            COUNTROWS ( DISTINCT ( SELECTCOLUMNS ( LinesInBands, "@Customer", Sales[customer_key] ) ) )
)
```

## Measures with unclear purpose

None. Every measure maps to a question in docs/semantic/business_problem.md.
