# B1 top area handoff

- p1-nav-summary: x 640, y 10, w 88, h 32; dark rounded button with white text; disabled state now uses the same dark fill and outline and white text; Summary target.
- p1-nav-growth: x 734, y 10, w 88, h 32; white rounded button, dark text, grey outline, pale hover; target empty.
- p1-nav-customers: x 828, y 10, w 88, h 32; white rounded button, dark text, grey outline, pale hover; target empty.
- p1-year-slicer: x 930, y 8, w 150, h 36; white dropdown, grey border, header hidden, zero padding; no selection set; untouched in this fix.
- p1-country-slicer: x 1100, y 8, w 164, h 36; white dropdown, grey border, header hidden, zero padding; no selection set; untouched in this fix.
- p1-sales-card: x 16, y 62, w 303, h 88; white card with outer grey border and internal outline disabled. Sales YoY % remains the reference value, with signed percent formatting, green value and vs 2012 title. Reduced padding and smaller reference text make room for the line. Sales Prior Year remains in the tooltip; the card is filtered to 2013.

Gaps: The updated card and button have not been rendered, so the reference line, its exact value, fit, and disabled button appearance remain unverified. The reference expression was already bound to Sales YoY %, whose model format includes a plus sign; lack of room is a possible cause, not a confirmed diagnosis. Card guidance recommends more height for a reference line and 8 px inner padding; this fixed-height design uses 2 px and needs visual review. The validator still reports both untouched slicers as below its 48 px minimum and warns about the existing title height. The sparkline remains omitted because the validator rejected the trend role. Growth and Customers targets are empty because those pages do not exist. The fixed 2013 card and Year slicer interaction remains a design decision. The course simplifies control sizing and assumes card sparkline support; a real project needs a fresh render and data verification before acceptance.

Validator last line: failed, 2 errors (PBIR_SLICER_HEIGHT_BELOW_FLOOR), 1 warning (PBIR_TEXTBOX_HEIGHT_BELOW_FLOOR on existing p1-title).
