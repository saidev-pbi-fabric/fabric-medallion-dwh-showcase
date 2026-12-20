# Mock-up redesign brief (2026-12-10)

Hand this brief to Claude or Codex to (re)build `docs/mockups/sales_review_mockup.html`. Real project practice, not course shortcuts: the mock-up is what the business approves before the Power BI build, so every visual must be a real Power BI visual type the semantic model can feed, with real numbers.

## Read first
- docs/semantic/business_problem.md (requester, 5 questions, rules)
- docs/semantic/model-docs/measures.md (29 measures you may use)
- docs/mockups/sales_review_mockup.html (current version; keep what is accurate)
- Design rules (Power BI report skill, design mode): `~/.claude/skills-for-fabric/plugins/powerbi-authoring/skills/powerbi-report-cli/references/design.md`, then `references/design/archetypes/executive-summary.md`, `analytical-canvas.md`, `chart-selection.md`, `visual-cookbook.md`, `layout.md`, `color.md`
- Theme: `~/.claude/skills/signature-design-system/SKILL.md` (Cohere light). Fit 1366 px wide, no page-level horizontal scroll.

## Rules
- Write only `docs/mockups/sales_review_mockup.html` (self-contained, inline CSS and SVG). Do not commit.
- No em or en dashes in visible text. No employer or company names.
- Never run bare python or node or an interactive program; write scripts to files and run them by path.
- Use only numbers given here or in business_problem.md; anything else is labelled "from model".
- Each page: a 1280x720 canvas card, tab strip at the top, and a Spec table under each canvas (visual, Power BI visual type, fields and measures, filters, interaction, question 1 to 5).

## Pages and numbers

1. Executive summary (Q1). KPI cards for 2013 with change against 2012 and a sparkline: Sales 16,344,878 (+179.8%); Orders 21,287 (+551.2% vs 3,269); Buyers 17,427 (+435.4% vs 3,255); Sales per Order 768 (-57.0% vs 1,787). Month-by-year heatmap (matrix, conditional formatting) of Sales, monthly values in business_problem.md and below. 100% stacked column Basket Orders by year: 2011 Bike only 2,216; 2012 Bike only 3,207, Bike + add-on 62; 2013 Bike only 1,205, Bike + add-on 8,501, Add-on only 11,581. Text box "what changed": lowest bike price 2,049 to 540 in 2012, orders +48% while sales -17%; add-ons from 2012-12-28, 11,581 add-on-only orders at about 51 each, 88% of 2013 bike orders also held an add-on; no product got cheaper year to year. Year and Country slicers on this page only.
2. Growth drivers (Q1 to Q3). Waterfall 2012 to 2013 by country: start 5,842,231; United States +3,810,305; Australia +2,210,510; United Kingdom +1,408,718; Germany +1,153,057; France +927,719; Canada +777,985; n/a +214,353; end 16,344,878. Waterfall by category: Bikes +9,514,264; Accessories +665,285; Clothing +323,098. Decomposition tree of Sales: root 29,356,250; United States 9,162,327 > Bikes 8,787,397 > Road Bikes 4,077,699, Mountain Bikes 3,417,285, Touring Bikes 1,292,413; other branches collapsed. Text: the US passed Australia in 2013 (5.24M vs 4.34M).
3. Products (Q2). Category bar with Sales and Sales Lines (Bikes 28,316,272 / 15,205; Accessories 700,262 / 36,092; Clothing 339,716 / 9,101). Product line bar (Road 14,622,850; Mountain 10,250,982; Touring 3,879,135; Other Sales 603,283). Top 10 products table with data bars (row 1 Mountain-200 Black- 46, 1,373,454; rows 2 to 10 "from model"). Clustered column by year and category, 2012 / 2013: Bikes 5,839,443 / 15,353,707; Accessories 2,146 / 667,431; Clothing 642 / 323,740.
4. Markets (Q3). 2013 bubble chart, x Buyers, y Sales per Buyer, size Sales: US 6,909 / 759 / 5,244,944; Australia 3,532 / 1,228 / 4,338,832; UK 1,867 / 1,136 / 2,121,398; Germany 1,701 / 1,036 / 1,761,691; France 1,696 / 929 / 1,575,769; Canada 1,402 / 774 / 1,085,577. Average lines and quadrant labels "Many buyers, low spend: raise spend" and "Few buyers, high spend: win buyers". Country table (all-dates values in business_problem.md section 6) with 2013 YoY % and arrows: US +265.6%, Australia +103.9%, UK +197.7%, Germany +189.4%, France +143.2%, Canada +252.9%.
5. Customers (Q4, Q5). Cards: Repeat Buyers 6,865; Repeat Buyer Sales % 77.0%; Add-on Return Rate 16.2% (2,766 of 17,026; add-ons started 2012-12-28, at most 13 months to return; bike-only buyers 37.0% with up to 3 years); Top 20% Buyers Sales % 66.4%. New buyers by first order year (2011 2,216; 2012 3,225; 2013 12,521; 2010 14 and 2014 506 partial). Age band Sales / Buyers: Under 35 7,745,490 / 4,967; 35 to 44 10,751,050 / 6,372; 45 to 54 6,811,410 / 4,300; 55 to 64 3,076,631 / 2,440; 65 and over 912,722 / 1,062; Unknown 58,947 / 31. Gender (Female 14,804,168; Male 14,522,393; n/a 29,689), Marital Status (Married 15,185,985; Single 14,170,265). Pareto line of cumulative sales share by buyer rank, 20% of buyers = 66.4% marked.
6. Customer detail (drill-through, Q4). Drill-through field Customer[Customer Number], Back button, header card, order table. Example: AW00012132, France, 5 orders, 13,294 sales, first order 2011-01-30, last 2013-10-17; order rows "from model".
Also a report tooltip page spec: hover a country to see Sales, Buyers, Sales per Buyer, YoY.

## Monthly sales (sales / orders), for the heatmap
2011: 469795/144, 466307/144, 485165/150, 502042/157, 561647/174, 737793/230, 596710/188, 614516/193, 603047/185, 708164/221, 660507/208, 669395/222.
2012: 495363/252, 506992/260, 373478/212, 400324/219, 358866/207, 555142/318, 444533/246, 523887/294, 486149/269, 535125/313, 537918/324, 624454/355.
2013: 857758/632, 771218/1421, 1049732/1690, 1045860/1612, 1284456/1792, 1642948/2007, 1371595/1875, 1545910/1964, 1447324/1884, 1673261/2131, 1780688/2087, 1874128/2192.

## Done means
The file opens in Edge at 1366 px with no horizontal scroll; every number matches this brief; the reply lists file size, one line per page, and anything not drawn or not verified.
