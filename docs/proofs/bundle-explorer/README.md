# Bundle and Return Explorer checks

Playwright captured these full-page screenshots of the local app in Microsoft Edge at 1366 x 768 with reduced motion on. All four show 2013.

| Screenshot | What to check |
| --- | --- |
| [Default](default.png) | Across all countries, 41.1% of Touring orders included helmets. The pair appeared in 304 buyers' first orders. |
| [Selected cell](selected-cell.png) | Clicking Road + Helmets changes the selected share to 32.9% and updates the buyer panel. |
| [Country](country.png) | Choosing Australia changes the new buyer total to 1,641. Of those buyers, 48 started with Touring + Helmets. |
| [Compare](compare.png) | Across all countries, 826 of 7,500 eligible add-on only buyers returned within 90 days (11.0%). |

## Results

Run `npm ci`, `npm test`, `npm run build` and `npm run check:edge` from `apps/bundle-explorer`. All 9 tests passed. TypeScript and Vite built the app and the build regenerated the offline mockup.

The local app and `mockup.html` each passed with reduced motion on and off. Grid clicks, keyboard selection, Year and Country changes, and switching Compare on and off worked in all four runs. Neither page showed console errors, uncaught errors or page-level horizontal scrolling at 1366 px.

## Round 2

All 12 tests passed and the build succeeded. At 1366 x 768, Edge showed an 18 px title on both the local preview and the offline mockup. Neither page had horizontal scrolling, console errors or uncaught errors.

With reduced motion on and off, selecting a ribbon updated the buyer panel. Grid selection, Year, Country and Compare worked on both pages. Reduced motion applied changes immediately. With motion on, the Touring + Helmets path differed at 50 and 500 ms after switching from 2012 to 2013. Both modes reached the same final state.

[Default](round2-default.png) | [Road + Helmets](round2-ribbon-selected.png) | [Grid](round2-grid-tab.png) | [Australia](round2-country.png) | [Compare](round2-compare.png) | [Year change at about 120 ms](round2-mid-transition.png)

## Round 2: look and feel (2026-12-19)

Smaller header text (h1 18px, was 30px), a D3 flow view (bike types to add-ons, ribbon width is paired orders), a Flow and Grid tab, a ring for the 90-day return rate, and D3 transitions (ribbons morph, numbers count, ring sweeps, panel slides). Reduced motion turns every transition off.

- round2-default.png: flow view, Year 2013, All countries.
- round2-ribbon-selected.png: a ribbon selected, right panel updated.
- round2-mid-transition.png: about 120 ms after a Year change.
- round2-country.png and round2-compare.png: Country Canada, then Compare on.
- round2-grid-tab.png: the exact-percentage grid, one tab away.

Check (`npm run check:round2`, Edge, 1366 px, app and offline mockup, reduced motion on and off): 4 of 4 PASS. h1 is 18px, no console errors, no page-level horizontal scroll, ribbon path differs mid-transition with motion on and is instant with motion off. Tests: 12 passed (9 old, 3 new for the flow layout).

Bugs found by the browser check, not by the tests: d3 transitions were tree-shaken out of the build (fixed with an explicit d3-transition import), and a caption overlapped the last bar row (grid row span 8, now 9).

## Round 3

Run `npm run build` and `npm run check:round2` in the app folder. The check uses Edge at 1366 px and compares the rings and funnel with `summarize()` for each window. It checks the local app and offline mockup with reduced motion on and off. The screenshots show the app with reduced motion on.

- [Default](round3-default.png) shows Touring + Helmets with no returns in 90 days.
- [30 days](round3-window-30.png) and [180 days](round3-window-180.png) show how the follow-up window changes the eligible group for Mountain + Helmets.
- [Collapsed note](round3-note-collapsed.png) shows Full history below the ring.
- [Grid](round3-grid-tab.png) shows Road + Helmets. [Canada](round3-country.png) compares that pair with add-on only orders.

## Round 4

Run `npm test`, `npm run build` and `npm run check:round2` in the app folder. The check opens only the local app and offline mockup in Edge at 1366 x 768. It uses fresh browser contexts for each motion setting. It starts and stops Vite.

- [Light](round4-light-default.png) and [Night](round4-night-default.png) show the selected count, all-bike totals and top three add-ons.
- [Pin form](round4-pin-form.png) and [flight to the badge](round4-mid-flight.png) show the same Mountain proposal. The flight capture pauses the animation at 320 ms.
- [Decision columns](round4-drawer-columns.png), [History](round4-history.png) and [Analyst permissions](round4-analyst-disabled.png) cover review and follow-up. The demo starts empty.

The check reloads a pin, reviews two proposals, adds a comment, reads the copied summary, checks three CSV rows and reopens two filter combinations. It checks text contrast, heading size, page width and console errors. All captures except the flight use reduced motion.

Over four idle seconds, Edge processes used 2.52% of one CPU core for the app and 2.59% for the mockup with dots moving. Reduced motion measured 1.07% and 1.42% respectively. These are brief samples of the launched Edge instance, including browser overhead. The renderer main thread alone used 0.26% and 0.24% with motion.
