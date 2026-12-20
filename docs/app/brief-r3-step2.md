# Codex brief: round 3 step 2, window picker, "How to read this" note, legends, polish

Real project practice: build and review as a real project would. Say in the handoff what you simplified.
Touch only: apps/bundle-explorer/ (src, index.html, check-round2.mjs, README; NOT data/snapshot.json), docs/proofs/bundle-explorer/ (new round3 files, README). No Fabric, no sign-in, no push, no commit. Keep all numbers coming from data.ts (summarize). Part of the data is ready: summarize(year, country, windowDays) supports 30, 60, 90, 180.

## Why (owner feedback, 2026-12-19)
First-time readers cannot tell what the colours, widths, ring and the numbers 189, 102 and 3 mean. The owner wants: a window picker, a "How to read this" note with a small funnel diagram, legends, and more polish and finish. Keep the flow chart, the grid tab, the ring and the transitions from round 2.

## Changes
1. Window picker in the Buyer returns panel: segmented control 30, 60, 90, 180 days (default 90). Arrow keys move, aria-checked/radiogroup semantics. The ring caption, the eligible line, the Compare ring and the note all use the chosen window. Changing it animates the ring sweep and the numbers (reduced motion: instant).
2. "How to read this" note under the ring: a small D3 funnel, three stacked horizontal bars with numbers, for the selected pair and window:
   - All first-time buyers in this group (example 189)
   - Had a full window of follow-up (example 102), with the gap labelled "Too recent to judge: 87" (buyers minus eligible)
   - Came back within the window (example 3)
   Below it one plain sentence: "Rate = came back / full follow-up. Buyers whose first order was too close to the end of the data (2014-01-28) are left out so the rate is fair." The note is open by default on first load and collapses with a button "Hide" (state remembered in memory only, no storage). Bars grow with the same transition rules.
3. Legends (short, one line each, in the panel where they apply):
   - Flow chart: colour chip per bike type (matches the left bars), "Ribbon width = orders with that add-on", "Red outline = selected".
   - Ring and Full history bars: "Orange = came back, black = all first-time buyers".
   - Keep the grid scale legend.
4. Polish and finish: calmer ribbon colours (three muted hues, selected ribbon in the brand colour); clearer labels ("Bike type, orders" and "Orders with this bike", add-on counts as "orders"); consistent 8px spacing; panel headings aligned; focus rings visible; empty and zero states read well (for example "0 of 267 eligible buyers" says "None returned in this window"); tooltip text uses the same words as the labels. Keep type sizes from round 2 (h1 18px).
5. New pure helper in a new file src/funnel.ts: `funnel(group, windowDays)` returns {buyers, eligible, tooRecent, back} and the labels. Unit tests first (vitest): tooRecent = buyers minus eligible, never negative; back <= eligible; 90 day example from the snapshot matches the cohort fields.
6. Update check-round2.mjs (keep its name) to also check: picker changes the ring caption and the eligible text for 30, 60, 90, 180; the funnel numbers equal summarize() for the selected pair; the note collapses and reopens; legends are visible; h1 still at most 20px; no horizontal scroll at 1366 px; no console errors. Run every step with reduced motion on and off. Screenshots to docs/proofs/bundle-explorer/: round3-default.png, round3-window-30.png, round3-window-180.png, round3-note-collapsed.png, round3-country.png, round3-grid-tab.png, plus a short round3 section in the proofs README. Run the check yourself with Playwright msedge, local pages only, stop any server you start. If it fails, fix the cause and rerun (up to 3 rounds). Do not stop before the Edge check and screenshots are done.
7. Rebuild mockup.html through npm run build.

Test count before: `npm test` 19 passed. Test count after: at least 22 passed, 0 failed.
Done when: tests and build pass (quote the lines); the Edge check prints PASS for app and mockup with reduced motion on and off (quote the lines); the screenshot list exists; stdout ends with what you did not do.

Skill list (use or skip, with reason):
- USE `impeccable` (polish and craft rules), `emil-design-eng` (purposeful, fast, interruptible motion), `animation-vocabulary` (name the transitions in the handoff), `signature-design-system` (Cohere light tokens), `dataviz` (legends, colour and mark rules).
- USE agent-skills `frontend-ui-engineering`, `test-driven-development` (funnel tests first), `incremental-implementation`.
- SKIP `ui-ux-pro-max` (impeccable covers it); SKIP all Fabric, Power BI, Jira, email and LinkedIn skills.
Rules: never run bare python or node; use npm scripts and script files. No em or en dashes in any file. No absolute paths, IDs or customer names in files. Browser: Playwright msedge only, limited to the page checks above.
Click check: pick a ribbon, change the window to 30 and 180 days, collapse and reopen the note, switch to Grid and click a cell, change Year and Country, toggle Compare, with reduced motion on and off.
