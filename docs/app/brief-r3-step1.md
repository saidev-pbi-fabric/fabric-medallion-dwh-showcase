# Codex brief: round 3 step 1, add 30, 60 and 180 day return windows to the snapshot

Real project practice: build and review as a real project would. Say in the handoff what you simplified.
Touch only: scripts/09_app/03_bundle_snapshot_readonly.py, apps/bundle-explorer/data/snapshot.json (regenerated), apps/bundle-explorer/src/data.ts and src/data.test.ts (window support and tests). No Fabric write, no deploy, no commit, no push. Do not print the token. The Azure CLI is signed in (the access test passed in this same mode). Read-only model queries only.

## Why
The owner wants a window picker (30, 60, 90 or 180 days) for "back within N days". Today the snapshot holds only back90 and eligible90 per journey row.

## Do
1. Extend 03_bundle_snapshot_readonly.py: for each journey row also store eligibleN and backN for N in 30, 60, 90, 180, using the same rule as 90: eligible when (DATA_END - first_date).days >= N; back when any later order is on a later date and within N days of the first order. Keep the existing back90 and eligible90 fields unchanged. Add meta.windows = [30,60,90,180].
2. Run it: `python scripts/09_app/03_bundle_snapshot_readonly.py` from the repo root. It must print the parity line `parity new buyers 2013 ... PASS`. Report the printed lines.
3. data.ts: `summarize(year, country, windowDays = 90)` returns the cohort with fields `eligible` and `back` for that window (keep eligible90 and back90 names working so existing tests still pass). Rate uses the chosen window.
4. Tests first (vitest): 90 day results unchanged (826 of 7,500 add-on only, existing 9 tests untouched); for 30, 60 and 180 days eligible never exceeds buyers, back never exceeds eligible, back30 <= back60 <= back90 <= back180 and eligible30 >= eligible60 >= eligible90 >= eligible180 for every cohort in the snapshot; 180 day cutoff test: first orders after 2013-07-31 are not eligible.
5. Privacy: the snapshot holds counts only (no customer, order or name fields). Run a grep for those field names and report the count (must be 0).

Test count before: `npm test` 12 passed. Test count after: at least 15 passed, 0 failed.
Done when: parity PASS line quoted; npm test and npm run build pass (quote the lines); the printed 90-day add-on-only figure is still 826 of 7,500; the grep count is 0; stdout ends with what you did not do.

Skill list: USE agent-skills `test-driven-development` (tests first), `incremental-implementation`; SKIP all UI, Fabric, Power BI, Jira, email and LinkedIn skills (data step only).
Rules: never run bare python or node; run scripts by path and npm scripts. No em or en dashes. No absolute paths, IDs or customer names in files.
Click check: not applicable (no UI change in this step).
