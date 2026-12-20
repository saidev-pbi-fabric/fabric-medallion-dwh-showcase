# Bundle and Return Explorer

Open [mockup.html](mockup.html) in Edge for the offline version. It includes the snapshot, D3 and both fonts. No server or CDN is required.

For the local app, use Node.js 24 and npm in this folder.

```sh
npm ci
npm test
npm run build
npm run dev
```

Open the local address Vite prints. The build checks TypeScript, writes dist and regenerates mockup.html. The project disables dependency install scripts. Fontsource packages supply local Inter and Space Grotesk files. Playwright Core drives an installed Edge for checks only.

After building, run `npm run check:round2`. It starts and stops a local Vite server, checks both pages at 1366 px with reduced motion on and off, and saves seven round 4 screenshots in `../../docs/proofs/bundle-explorer/`.

## Read the results

Start in 2013 with All countries. Helmets appeared in 885 of 2,154 Touring orders (41.1%). Of the 304 buyers whose first order included that pair, none returned by the end of the sample. Select a ribbon or grid cell with a click, Enter or Space.

Select Mountain + Helmets to see how the rate works. At 90 days, 102 of 189 first-time buyers had enough follow-up. Three returned, so the rate is 2.9%. Use the arrow keys in the window picker to compare 30, 60, 90 and 180 days. Hide closes the explanation until you reopen it or reload the page.

Turn on Compare to see buyers whose first order contained only accessories or clothing. Try Australia.

The grid divides pair orders by orders for that bike type. Multiple add-ons can share one order. N/A means there is no denominator. Each bar spans the first-order group in its column. The colored part shows how many reached that stage. Counts keep zero returns visible. A later bike purchase can happen on any later date.

## Review a proposal

1. As Category Manager, choose a pair and a window. Select Pin as proposal, enter an action and expected result, then save. Each entry takes one line of up to 160 characters.
2. Switch Viewing as to Sales Lead. Open Decisions and approve or reject a proposal with a reason.
3. As Analyst, add a comment and read History. Reopen in explorer restores the bike, add-on, year, country and return window. The card always shows the original numbers.
4. Copy summary prepares plain text for one decision. Download CSV exports one row per decision. Reset demo data removes this explorer's decision history after confirmation.

This is a single-browser demo. Names are fictional. Role changes simulate permissions without authentication. The app keeps an event log in localStorage for the current origin. The offline file and the served app have separate storage. Use one tab at a time. Browser storage has no protection against local editing or concurrent writes. Use sample text only. Light is the default on each load. Night and the selected role last for the page session.

A shared implementation would replace the DecisionStore list and add methods with a database service, authenticate users and enforce roles and append-only writes on the server. The current app makes no requests for decisions.

## Source and limits

The local data/snapshot.json contains aggregates from the sales semantic model. All sums country rows including n/a. The four totals follow year and country. Sales has no currency label in the input. The sample ends on 2014-01-28. The flow excludes 19 undated lines and same-day repeat orders. The selected rate counts only buyers with a full observation window. Longer outcomes and reasons for returning are unknown.

For the default 90 days, the last eligible first order was on 2013-10-30. Of the 7,500 eligible buyers who started with add-ons only in 2013, 826 returned within 90 days (11.0%).
