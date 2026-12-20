# Codex brief: fix round 1, reconcile 90-day numbers, verify in Edge, make screenshots

Real project practice: build and review as a real project would. Say in the handoff what you simplified.
Work only inside this worktree. Touch: docs/app/, docs/notes/Fabric_App_Proposal_Bundle_Explorer.md (numbers only), apps/bundle-explorer/ (not data/snapshot.json), scripts/09_app/03_bundle_snapshot_readonly.py (path fix only), PLAN-bundle-explorer.md (tick boxes, numbers), docs/proofs/bundle-explorer/ (new). No Fabric, no sign-in, no push, no commit.

Fix round 1. Test count before: `npm test` 9 passed; `npm run test:parity` 8 passed and 1 failed. Test count after: all tests pass in one `npm test`, no failing mode.

Fix list (from an independent review):
1. Correct 90-day figures. Rule: first order on or before 2013-10-30 (data ends 2014-01-28, 90 days of follow-up). Snapshot is right: add-on only 826 of 7,500 (11.0%), Bike + add-on 12 of 2,414, Bike only 1 of 297. Update the proposal table (and its cutoff text, 2013-10-28 becomes 2013-10-30), the spec, the plan acceptance line, and the tests. Remove the deliberately failing parity mode and its npm script; keep one ordinary regression test for 826 of 7,500.
2. Remove the machine-specific OneDrive fallback path in scripts/09_app/03_bundle_snapshot_readonly.py; it must import 01_app_data_checks_readonly.py from its own folder only, and print a clear message if missing. (Copy that helper file into scripts/09_app/ of this worktree if it is not there.)
3. Fresh-clone check: `git clone` is not needed; instead delete node_modules and dist in apps/bundle-explorer, run `npm ci` (or `npm install` if there is no lockfile), `npm test`, `npm run build`. Report the result lines.
4. Edge check at 1366 px wide for both the app (`npm run dev` or `npm run preview`) and `mockup.html`: click a grid cell, change Year and Country, toggle Compare, reduced motion on and off, console errors, page-level horizontal scroll. Use the existing apps/bundle-explorer/check-edge.mjs if it works; fix it if not. Use Playwright with channel msedge, one command, report pages only. Stop any server you start.
5. Screenshots into docs/proofs/bundle-explorer/: default view, a selected cell, Country changed, Compare on, each as PNG, plus a README.md that says what each shows and the check results.
6. Tick the PLAN Done-when boxes you now meet (steps 2, 3, 5). Leave steps 4 and 6 open.

Skill list: USE agent-skills `test-driven-development` (tests change first, then code), `debugging-and-error-recovery` if anything fails; USE `signature-design-system` only to keep the theme; SKIP Fabric and Power BI skills.
Rules: never run bare python or node; use npm scripts and script files. No em or en dashes. No absolute paths or IDs in files. Browser run: Playwright msedge only, limited to the page checks named here.
Done when: items 1 to 6 done; stdout ends with test count after, build result, Edge check result, screenshot file list, anything not done.
Click check: click a grid cell, change Year and Country, toggle Compare, with reduced motion on and off (item 4).
