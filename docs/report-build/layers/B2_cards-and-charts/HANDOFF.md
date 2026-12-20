# B2 handoff

- p1-orders-card: x 331, y 62, w 303, h 88; copied Sales card, Orders 2013, no change value or trend.
- p1-buyers-card: x 646, y 62, w 303, h 88; copied Sales card, Buyers 2013, no change value or trend.
- p1-sales-per-order-card: x 961, y 62, w 303, h 88; copied Sales card, Sales per Order 2013, no change value or trend.
- p1-sales-by-month-and-year: x 16, y 160, w 410, h 544; matrix bound to month, year and Sales, with 2011 to 2013 filter.
- p1-basket-orders-by-year-and-basket-type: x 436, y 160, w 420, h 544; 100% stacked column, year and basket type, labels and top legend.
- p1-what-changed: x 866, y 160, w 398, h 544; static textbox with requested text, white fill and border.

Gaps: Matrix gradient and Orders tooltip are not implemented. The pivotTable catalog lists no tooltip role. Chart series colors are not assigned. Card padding and text colors follow the existing Sales card rather than all requested explicit settings. Matrix totals, widths, full number display, chart axis range, labels, textbox fit, visual values and overall appearance require rendered verification. A rendered screenshot was not captured. The report is not ready to pass the brief. The course simplifies production review by parking comparative indicators and trends, and this build has not had an independent visual or data review.

Validator last line: result failed, 2 errors and 1 warning. Both errors are PBIR_SLICER_HEIGHT_BELOW_FLOOR in the existing Country and Year slicers; the warning is PBIR_TEXTBOX_HEIGHT_BELOW_FLOOR in the existing title. No errors were reported in the six new visual files.
