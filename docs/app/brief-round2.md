# Codex brief: look and feel round 2 (typography, D3 flow view, transitions)

Real project practice: build and review as a real project would. Say in the handoff what you simplified.
Work only inside this worktree. Touch: apps/bundle-explorer/ (src, index.html, check-edge.mjs, README, tests; NOT data/snapshot.json), docs/proofs/bundle-explorer/ (new round2 files), docs/app/ (notes). No Fabric, no sign-in, no push, no commit.

## Why (owner feedback, 2026-12-19)
The owner likes the layout and the clicks (60 to 70 percent there) but says: (1) the header text is too big; (2) the screen is static, so add transitions that help; (3) it still looks like a Power BI dashboard. Use D3 properly so it looks clearly different from a Power BI report: more scale, more polish, motion that explains change.

## Changes
1. Type scale down. h1 about 18px (now 30). KPI numbers about 22px (now 27). Section titles about 15px. Return-rate headline about 30px (now 38). Slim header bar, one row, tighter vertical padding. Keep the Cohere light theme (signature-design-system). Check at 1366 px wide: whole app visible without feeling oversized.
2. New main view, left panel: a D3 flow chart (alluvial style). Left nodes: Road, Mountain, Touring (height by orders in scope). Right nodes: add-on types (height by paired orders). Ribbons between them (width by paired orders, d3 path from d3-sankey style layout or hand-built with d3.area / bezier links; do NOT add a new dependency unless d3-sankey is already installable and small; hand-built is fine). Click a ribbon to select that bike plus add-on pair (same state as the grid today). Hover a ribbon: other ribbons dim, a small tooltip shows share and counts. Selected ribbon is highlighted with the brand colour.
3. Keep the existing grid as a second tab in the same panel ("Flow" default, "Grid" second) so exact percentages stay one click away. Tab control is keyboard accessible (arrow keys, aria-selected). Ribbons are focusable (tabindex, role=button, aria-label with pair and share, Enter and Space select).
4. Right panel: replace the big number with a D3 ring (arc) for the 90-day return rate, with the centre showing the percent and a caption. The Compare toggle draws a second, smaller ring for add-on only. Full history stays as bars.
5. Transitions (D3 transitions, 300 to 450 ms, ease cubic-out, short stagger):
   - Year or Country change: ribbons and node heights morph to new values; KPI numbers count up or down to the new value; ring sweeps to the new angle; bars grow.
   - Select a pair: old ribbon fades to normal, new ribbon rises, right panel content cross-fades and slides 8px.
   - First load: nodes grow in, then ribbons draw in.
   - Reduced motion (prefers-reduced-motion: reduce): duration 0, no sliding, no counting. State still changes instantly.
   - Do not animate layout properties of big areas; animate transform, opacity, SVG path d, stroke-dashoffset.
6. Keep every number identical to today. Counts and shares come only from data.ts (summarize). Put the ribbon layout in a pure function in a new file (src/flow.ts) with unit tests: ribbon widths sum to the paired orders in scope; node heights sum to total orders; empty scope returns no ribbons.
7. Keep keyboard use and screen reader text. Do not break aria-live on the return panel. Colour is never the only signal (selected ribbon also gets a thicker outline).
8. Rebuild mockup.html with the existing npm run build (inline.mjs).

## Done when
- Test count before: `npm test` 9 passed. Test count after: at least 12 passed (9 existing plus at least 3 new for flow.ts), 0 failed.
- `npm run build` passes (tsc, vite, offline mockup.html).
- Edge check (Playwright, channel msedge, one command, local pages only, stop any server you start), update check-edge.mjs: at 1366 px for app and mockup.html: h1 computed font-size at most 20px; no page-level horizontal scroll; no console errors; click a ribbon (selection changes, right panel changes); switch to Grid tab and click a cell; change Year; change Country; toggle Compare; each with reduced motion on and with it off. With it on, assert transition durations are zero or no animation runs (state is correct immediately). With it off, assert an in-flight transition exists after a Year change (for example ribbon path d differs between 50 ms and 500 ms) and the final state equals the reduced-motion state.
- Screenshots into docs/proofs/bundle-explorer/ named round2-default.png, round2-ribbon-selected.png, round2-grid-tab.png, round2-country.png, round2-compare.png, plus round2-mid-transition.png (taken about 120 ms after a Year change). Add a short round2 section to the proofs README.
- stdout ends with: test count after, build result, Edge check result per item, screenshot list, what you did not do.

Skill list (use or skip, with reason):
- USE `impeccable` (polish and craft rules for the visual round; load it first, follow its checks).
- USE `emil-design-eng` (motion taste: purposeful, fast, interruptible).
- USE `animation-vocabulary` (names for the transitions in the handoff).
- USE `signature-design-system` (keep Cohere light tokens).
- USE `dataviz` (colour, marks and axis rules for the D3 charts).
- USE agent-skills `frontend-ui-engineering`, `test-driven-development` (write flow.ts tests first), `incremental-implementation` (small steps, run tests each step).
- SKIP `ui-ux-pro-max` (impeccable already covers it), SKIP all Fabric, Power BI, Jira, email and LinkedIn skills (not this task).

Rules: never run bare python or node; use npm scripts and script files. No em or en dashes in any file. No absolute paths, IDs or customer names in files. Browser run: Playwright msedge only, limited to the page checks named here.
Click check: click a ribbon, switch to the Grid tab and click a cell, change Year and Country, toggle Compare, with reduced motion on and off.
