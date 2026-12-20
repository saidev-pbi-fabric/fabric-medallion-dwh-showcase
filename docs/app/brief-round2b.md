# Codex brief: round 2 part B, Edge check and screenshots only

Real project practice: build and review as a real project would. Say in the handoff what you simplified.
Work only inside this worktree. Touch: apps/bundle-explorer/check-edge.mjs, docs/proofs/bundle-explorer/ (new round2 files, README), and a source file in apps/bundle-explorer/src only if the check finds a real bug. No Fabric, no sign-in, no push, no commit. Part A already built the look and feel (src/flow.ts, main.ts, style.css, index.html); tests pass (12) and the build passes. Do not redo it.

## Do
Update check-edge.mjs and run it once with Playwright, channel msedge, local pages only (the dev server or preview for the app, and the offline mockup.html). Stop any server you start. At 1366 px wide, for both pages:
- h1 computed font-size at most 20px; no page-level horizontal scroll; no console errors.
- Click a ribbon (selection changes, right panel changes). Switch to the Grid tab and click a cell. Change Year. Change Country. Toggle Compare.
- Run every step with reduced motion on and with it off. With it on, state is correct at once. With it off, a ribbon path d differs between 50 ms and 500 ms after a Year change, and the final state equals the reduced-motion state.
- Screenshots into docs/proofs/bundle-explorer/: round2-default.png, round2-ribbon-selected.png, round2-grid-tab.png, round2-country.png, round2-compare.png, round2-mid-transition.png (about 120 ms after a Year change). Add a short round2 section to the proofs README with the check results.
If a check fails, fix the cause in src, re-run npm test and npm run build, and re-run the check (up to 3 rounds).

Test count before: npm test 12 passed. Test count after: at least 12 passed, 0 failed.
Done when: stdout ends with test count after, build result, Edge result per bullet, screenshot list, what you did not do.
Skill list: USE `impeccable` and `emil-design-eng` only if a visual or motion bug needs fixing; USE agent-skills `debugging-and-error-recovery` if a check fails; SKIP all Fabric, Power BI, Jira, email and LinkedIn skills.
Rules: never run bare python or node; use npm scripts and script files. No em or en dashes. No absolute paths, IDs or customer names in files. Browser: Playwright msedge only, limited to the page checks above.
Click check: click a ribbon, switch to Grid and click a cell, change Year and Country, toggle Compare, with reduced motion on and off.
