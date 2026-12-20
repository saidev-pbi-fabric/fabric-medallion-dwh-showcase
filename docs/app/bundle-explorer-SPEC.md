# Bundle and Return Explorer

A sales manager can check which accessories or clothing customers buy with each bike and whether first-time buyers return. One local screen links two views. A pair can share orders with other pairs, so percentages need not add to 100%.

## Screen and acceptance

1. Open the offline mockup or local app. Year starts at 2013 and offers 2011 through 2013. Country starts at All and includes n/a. Sum sales, orders, buyers and new_buyers from model_totals by year and country, including n/a in All. Use model_totals_year for checks only. The snapshot gives no currency.
2. Read the add-on rows across Road, Mountain and Touring. For each year, country and bike, divide pairs.orders for that addon by bike_orders.orders after summing. Show one decimal and a common color scale. A missing pair counts as zero. Show N/A for no bike orders. Ignore pairs.sales.
3. Click a cell or use Tab and Enter or Space. Keep focus and mark the selection. Touring Bikes + Helmets starts selected. Filter journeys by first_year, country, kind pair, key1 bike and key2 addon. Show buyers, came_back and later_bike through meta.data_end. Later means a later date. Separately show back90 / eligible90, excluding buyers without the full 90 days. A missing denominator has no rate.
4. Toggle Compare to put kind basket, key1 Add-on only beside the pair. Exclude kind bike and other baskets. Change Country to Australia and change Year. Keep the pair and toggle while refreshing totals, grid and both groups. State the sample cutoff and later-date rule.
5. Check 2013 All in Vitest. Expect 12,521 new buyers, 41.1% Touring with Helmets, 304 first buyers and zero back. Add-on only has 826 of 7,500 back within 90 days (11.0%) and zero later bike buyers.

## Implementation and review

From apps/bundle-explorer run `npm install`, `npm test`, `npm run dev` and `npm run build`. Use Vite, strict TypeScript, D3 and plain CSS. Keep pure calculations in src/data.ts beside data.test.ts. Use camelCase locally and keep snapshot field names at the boundary. For example, `const share = orders ? paired / orders : null`. Render from src/main.ts. Inline the built page for mockup.html to prevent drift.

Always check the real snapshot, empty groups, keyboard selection, motion preferences and Edge at 1366 px without horizontal scrolling. Ask before changing definitions or source. Never edit the snapshot, expose individual records or publish. The local demo never connects to Fabric and keeps its snapshot. The Fabric app (apps/bundle-explorer-fabric) has no snapshot: it reads sm_dwh_sales live at open through the semantic model connector, counts only, and filters in memory. Its screen shows "Loading from the semantic model" until the data arrives, and an error with a Retry button if the read fails. The sample cannot explain why someone returned. No open questions block the local demo.

## 2013 return window

The sample ends on 2014-01-28. Buyers whose first order was on or before 2013-10-30 have 90 full days of follow-up. Within that window, 12 of 2,414 Bike + add-on buyers (0.5%) and 1 of 297 Bike only buyers (0.3%) returned.
