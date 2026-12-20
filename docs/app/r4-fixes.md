# Round 4 persona fixes

Flow stays open on first visit. Switching to Grid would make it easier to scan percentages, but it would hide the order paths. The ranked strip gives the top three results without a tab change.

| Item | Before | After | Status |
| --- | --- | --- | --- |
| 1 | The add-on count looked like the count for the selected bike. | The heading says "Orders with any bike type". The selected ribbon shows its pair count. Touring plus Helmets shows 885 against 3,152 across bike types in 2013. | Fixed |
| 2 | "This group" left the first order unclear. | The panel and funnel name the bike and add-on in the first order. The rate sits above the count of eligible buyers. | Fixed |
| 3 | Early counters looked like final results. | A loading placeholder covers the initial calculation. Final counts fade in while the full ribbon shapes remain visible under the drawing animation. Counts roll only after filter or window changes. | Fixed |
| 4 | The two return counts seemed to conflict. | The rate names its window. Full history labels the cutoff and includes any later order through that date. For Mountain plus Helmets, 3 returned within 90 days among eligible buyers and 19 returned by the cutoff across the full group. | Fixed |
| 5 | Readers had to trace ribbons to rank pairs. | Three clickable results below Flow show share and orders, ranked by paired orders for one bike. | Fixed with the owner's alternative. Skipped Grid as default per the addendum. |
| 6 | "Too recent to judge" sounded like a warning about the order. | The exclusion line gives the buyer count and the follow-up period they lacked. | Fixed |
| 7 | No way to take a finding to a meeting. | Pin the pair and open Decisions. Copy summary gives one decision and Download CSV gives all decisions with filters, counts and cutoff. | Fixed through Share out. No separate raw data export was requested. |
| 8 | Grid percentages lacked a denominator. | A line below Grid explains that each percentage uses orders for that bike type. | Fixed |

## Review

The Edge check covers the app and the offline page at 1366 px with both motion settings. It also checks for clipped chart labels after switching to a small market. Screenshots and the test procedure are in [the proof folder](../proofs/bundle-explorer/README.md).

Dataviz was unavailable. The review used the existing D3 calculations and the persona's example counts. The local signature design reference supplied the color tokens. No external repository was updated. UI UX Pro Max was redundant with Impeccable. Fabric, Power BI, Jira, email and LinkedIn skills were outside the brief.

