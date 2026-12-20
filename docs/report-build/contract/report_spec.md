# Report spec summary (generated, do not edit)

Source: report_spec.json. Canvas 1280 x 720. Boxes are x, y, width, height in pixels.

## Page 1: Summary

| Visual | Power BI type | Box(es) | Checked numbers |
|---|---|---|---|
| Page navigator | Page navigator (3 buttons) | 640,10,276,32 | no |
| Year slicer | Slicer (dropdown) | 930,8,150,36 | no |
| Country slicer | Slicer (dropdown) | 1100,8,164,36 | no |
| Sales card | Card (new) with sparkline | 16,62,303,88 | yes |
| Orders card | Card (new) with sparkline | 331,62,303,88 | yes |
| Buyers card | Card (new) with sparkline | 646,62,303,88 | yes |
| Sales per Order card | Card (new) with sparkline | 961,62,303,88 | yes |
| Sales by Month and Year | Matrix with conditional formatting | 16,160,410,544 | yes |
| Basket Orders by Year and Basket Type | 100% stacked column chart | 436,160,420,544 | yes |
| What changed | Text box (static text) | 866,160,398,544 | no |

## Page 2: Growth

| Visual | Power BI type | Box(es) | Checked numbers |
|---|---|---|---|
| Page navigator | Page navigator (3 buttons) | 640,10,276,32 | no |
| Sales Change by Country | Waterfall chart | 16,62,700,260 | yes |
| Sales Change by Category | Waterfall chart | 726,62,538,260 | yes |
| Markets 2013 | Scatter chart (bubble) | 16,332,640,372 | yes |
| Top 10 Products by Sales | Table with data bars | 666,332,598,262 | yes |
| Reading the growth | Text box (static text) | 666,604,598,100 | no |

## Page 3: Customers

| Visual | Power BI type | Box(es) | Checked numbers |
|---|---|---|---|
| Page navigator | Page navigator (3 buttons) | 640,10,276,32 | no |
| Repeat Buyers, Repeat Buyer Sales %, Top 20% Buyers Sales % | Card (new) | 16,62,303,88; 331,62,303,88; 961,62,303,88 | yes |
| Add-on Return Rate | Card (new) | 646,62,303,88 | yes |
| New Buyers by First Order Year | Clustered column chart | 16,160,400,270 | yes |
| Sales and Buyers by Age Band | Clustered bar chart | 426,160,440,270 | yes |
| Cumulative Sales Share by Buyer Rank | Line chart (Pareto) | 876,160,388,270 | yes |
| Customers by Sales | Table | 16,440,620,264 | yes |
| Reading the customers | Text box (static text) | 646,440,618,264 | no |

## Page 4: Customer detail (hidden, drill-through)

| Visual | Power BI type | Box(es) | Checked numbers |
|---|---|---|---|
| Back button | Button (action: Back) | 1100,10,164,32 | no |
| Header cards (6) | Card (new) | 16,62,240,88; 266,62,190,88; 466,62,190,88; 666,62,200,88; 876,62,190,88; 1076,62,188,88 | yes |
| Orders of this customer | Table | 16,160,800,250 | yes |
| Sales by Order | Clustered column chart | 826,160,438,250 | yes |
| Page setting | Drill-through page | page level | no |
| How this page works | Text box (static text) | 16,420,1248,284 | no |

## Open decisions

- D6 Behaviour to settle in the build test: Year slicer vs cards fixed to 2013; waterfall bindings (opening, per country change, closing); Age Band and Basket Type are disconnected tables, so their selections need logic in the target visuals; New Buyers year selection passes a calendar year, not a first order cohort; order dates need a sales-activity date, not plain Date[Date] min and max. The page 1 and page 4 build tests answer these.
