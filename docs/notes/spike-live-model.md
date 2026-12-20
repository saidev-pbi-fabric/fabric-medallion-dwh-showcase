# Spike: live read of sm_dwh_sales from a deployed Fabric app

Date: 2026-12-20. Question: can the deployed app read the semantic model directly, read-only, through the Rayfin semantic model connector, instead of the saved snapshot file?

Answer: Yes for the three checks that were run. The full journeys data is not yet proven live. Tags: [live] means run this session.

## 1. Options (short)

| Option | What it is | Gain | Cost or risk |
|---|---|---|---|
| A. Query per screen | Every filter change sends DAX | Always current | Each change waits 0.3 to 1.2 s per query [live]. Many changes send many queries. The model works on every click. |
| B. Query at load, keep in memory | One batch of queries at open, same row shapes as snapshot.json, then filters run on the kept rows | Filters stay instant. `data.ts` can stay as it is. One model call per visit. | One wait at open. The journeys query is not measured yet. A row cap can cut results with no warning. |
| C. Keep the file, refresh it by a schedule | Script or job rebuilds snapshot.json, app is redeployed | No browser sign-in to the model. App opens at once. | Not live. Needs a scheduler and a redeploy for each refresh. The owner's intent was one live model for the report and the app. |
| D. Do nothing | Keep the file by hand | Zero work | The link between report and app stays by hand. |

Pick: **B**, because it keeps the app code almost as it is and gives the live link the owner asked for.

Facts that would change the pick:
- The full journeys query takes more than about 20 s at open, or hits the row cap: choose C, or split into A for the drawer only.
- The sample data never changes (data ends 2014-01-28): if no one needs freshness, C or D is enough and B only adds the live link as a goal.
- Users without model access must open the app: B fails for them. Then the app needs the file (C) as the fallback.

## 2. Test setup

- Test app `bundle-explorer-live-spike`, a copy of the template, new item in the same workspace. The real app `bundle-explorer-decisions` and its saved data were not touched. I emptied the copy's deploy record first, so the deploy could not target the real app.
- Connector `sm_dwh_sales` (type fabric-semanticmodel, delegated sign-in), added with `rayfin connector add`, then `pack:add connectors` and `pack:add analytics`.
- Terra wrote the page and its tests. Claude wrote and validated the three DAX files by REST before any page work (DAX gate).
- Deploy result [live]: runtime, connectors and static hosting `success`. The connector row says `skipped, non-graphql-connector`. That is the documented path for this connector type, and the live result below proves it.
- Source kept in `apps/bundle-explorer-live-spike/`. Proof pictures in `docs/proofs/live-spike/`.

## 3. Checks

| # | Check | Result | Proof |
|---|---|---|---|
| 1 | Deploy of the test app with the connector | PASS | `components: runtime success, connectors success, staticHosting success` |
| 2 | 2013 All new buyers = 12,521 | PASS | Page: `Q1 ... 12521 / 12521 / PASS`. Same query by REST: `NewBuyers 12521` |
| 3 | Touring + Helmets = 41.1% | PASS | Page: `41.1% (885 of 2154) PASS`. REST: `TouringWithHelmets 885, TouringOrders 2154` |
| 4 | Add-on only back in 90 days = 826 of 7,500 | PASS | Page: `11.0% (826 of 7500) PASS`. REST: `Back90 826, Eligible90 7500` |
| 5 | Aggregates only, no customer rows | PASS | Page shows 3 aggregate rows (Q1 also returns a sales total and order count by year). Q3 works per customer inside the model and returns one row of 3 counts. |
| 6 | Load time | PASS, measured | See section 4 |
| 7 | Permission the signed-in user needs | PASS, recorded | See section 5 |
| 8 | What a user without access sees | PARTLY | Signed-out visitor: PASS. Signed-in user without model access: NOT TESTED, see section 5 |
| 9 | Spike gates: typecheck, lint, tests, build | PASS | `Tests 155 passed (155)` in 13 files (template copy had 210 in 20 files; 8 explorer test files removed, 1 spike test file added). `tsc -b` and `eslint .` exit 0. Build passed. |

## 4. Load time [live]

| Run | Q1 totals | Q2 pair | Q3 add-on | Total |
|---|---|---|---|---|
| 1st page run, first visit of a new browser session | 8,287 ms | 375 ms | 1,201 ms | 9,864 ms |
| 2nd test, first run on page | 954 ms | 321 ms | 1,234 ms | 2,510 ms |
| 3rd test (after review fix), first run on page | 7,616 ms | 408 ms | 1,513 ms | 9,538 ms |
| 3rd test, "Run again" | 612 ms | 339 ms | 1,506 ms | 2,457 ms |
| 2nd test, "Run again" | 429 ms | 337 ms | 1,192 ms | 1,958 ms |

- Page open to table, including the sign-in redirect: 16.6 s and 20.4 s (headless Edge, 2 runs).
- The first query was the slow one in 2 of 3 first runs (7.6 s and 8.3 s). The cause was not isolated (token, connector start or model warm-up). Later queries take 0.3 to 1.2 s.
- Direct REST for the same queries: 1.46 s, 0.30 s, 1.57 s.
- Not measured: the full journeys query (the snapshot holds 313 journey rows, 293 pair rows, 57 bike-order rows, 38 total rows, 166 KB). One cell of it ran in 1.2 s. The full table may take much longer.

## 5. Permission and access

- The signed-in test user is a workspace Admin on the model's workspace [live, role list]. Workspace Admin includes Build on the model [inferred]. The least role that works was not tested.
- Installed Rayfin guide: a missing Build permission comes back as `{status: 'error', error: {category, message, code}}`. Learn (cited in the concept review): each caller needs the model permissions, including Build. [docs]
- Delegated sign-in: the query runs as the person who opens the app. The browser sends the query and the connector name. The workspace and item ids stay on the Rayfin side.
- Signed-out visitor [live]: the app shows "Sign in to continue. This app is private." and no data. Picture: `docs/proofs/live-spike/signed-out.png`.
- Signed-in user without model access: **not tested**. It needs a second account. The page prints category, code, message and cause in an alert block, so the failure would be visible. The analytics skill names `401 GroupNotAccessible` for this case [docs, not seen live]. Next step: the owner opens the test app from an account that has no access to sm_dwh_sales.

## 6. Recommendation

Adopt B in two steps:
1. Measure the full journeys DAX in the test app (one more query, same method). Go on only if the open wait stays under about 20 s and no row cap is hit.
2. Then change the real app (list below). Keep snapshot.json as the offline fallback until step 1 passes.

## 7. What changes if live mode is adopted

- `scripts/09_app/03_bundle_snapshot_readonly.py`: its logic (per-order sets, first order, 30/60/90/180 day windows) moves into DAX files, or the script stays as the independent check that the live numbers match.
- `src/explorer/data.ts` and `data.spec.ts`: read from loaded rows, not `import snapshot.json`. Keep the same field names so the number tests (12,521; 41.1%; 826 of 7,500) still run, now against a fixture.
- `src/explorer/main.ts`, `App.tsx`: add a loading state, an error state and a retry. The app starts after the load, like the decision store does now.
- New: `pack:add connectors` and `analytics`, the connector in `rayfin/rayfin.yml`, query files in `src/queries/`.
- Privacy rule: `rayfin connector add` writes the workspace and item ids into `rayfin/rayfin.yml`. The repo rule bans ids in repo files. Use a placeholder in git and fill the ids at deploy time, and add a check to the privacy script.
- `docs/diagrams/bundle-explorer-architecture.archify.json` (branch feature/11-process-pages): the "Export script", "snapshot.json" and "Local explorer" nodes lose the file path. Add a flow from "Semantic model" to "Fabric app" labelled "live DAX at load, as the user". The "Counts file" stage becomes optional fallback or goes. Rebuild the HTML, SVG and PNG.
- `docs/app/bundle-explorer-SPEC.md`: "Never ... connect to Fabric" holds only for the local demo. State that the Fabric app connects live and that the local demo keeps the file.
- Tests: the 3 number checks stay on a fixture. Add a deployed-app check (like `scripts/09_app/05_live_spike_run_readonly.mjs`) and a no-access check.
- Access: each viewer needs access to the model. Decide who gets it before sharing the app.

## 8. Limits of this spike

- Three queries, one year, country All. Country filters and the other years were not run live.
- The same-day tie rule for first orders is replaced in DAX by "first order date". It gave the same Q3 numbers.
- Two page runs plus one re-run. Not a load test.

## 9. Full journeys measure (2026-12-20, decision gate for adopting live mode)

Gate set by the owner: adopt only if the open wait stays under about 20 s with no row cap.

Result: **FAIL on time, PASS on correctness. Live mode was not adopted in the real app.**

| Check | Result | Proof |
|---|---|---|
| Journeys DAX returns the same table as the snapshot | PASS | `rows live 313 snapshot 313`, `mismatched rows 0`, `PARITY PASS` (all 13 count fields on every row) |
| No row cap hit | PASS | 313 rows returned, the same as the snapshot. A cap would show fewer. |
| Open wait under about 20 s | FAIL | REST query seconds: 22.6, 25.5 (first version, before a bug fix), 23.4 and 24.3 (final). In the browser the first query was 2 to 7 s slower than REST, so about 25 to 30 s is expected. Not run in the browser. |

Where the time goes [live]: each of the three parts (basket, bike, pair) takes 22.7 to 26.7 s alone, so the shared per-customer step costs about 20 s. It runs 6 lookups for each of 18,482 customers. A faster build from a customer-day table failed: `GROUPBY` allows only plain aggregations, and `NATURALINNERJOIN` finds no common column after a `GROUPBY` (error text quoted in docs/skill-lessons.md).

Options for the owner (the first is my pick):
1. Add the first-order date per customer to the model or the gold layer (a model change). The journeys query then needs no per-customer lookup and should take a few seconds. Needs the owner's yes because it changes the model and the report's source.
2. Accept a 25 to 30 s wait with a clear loading screen. Works today, poor first impression.
3. Keep the file and refresh it by a schedule (option C above).

Files: `apps/bundle-explorer-live-spike/src/queries/spike/q4_journeys.dax`, generator `scripts/09_app/09_build_journeys_dax_readonly.py`, parity script `scripts/09_app/08_live_journeys_parity_readonly.py`.

## 10. Adoption in the real app (2026-12-20)

Owner decision (his words, 2026-12-20): the app must read the semantic model directly; this is a showcase of the capability, not a fast solution. So the 25 to 30 s load is accepted and the gate in section 9 is waived. No speed work was done.

Done in `apps/bundle-explorer-fabric`:
- Five DAX files in `src/queries/live/` replace snapshot.json. Row-by-row check against the old snapshot before any app code: `bike_orders 57/57, pairs 293/293, journeys 313/313, model_totals 38/38, model_totals_year 6/6, mismatched 0, ALL PARITY PASS` (`docs/proofs/fabric-live/README.md`).
- `src/explorer/live.ts` runs the five queries in parallel at open. `data.ts` is filled by `setSnapshot`. `App.tsx` shows "Loading from the semantic model", an error with category and code, and a Retry button. There is no file fallback.
- `snapshot.json` is deleted from the Fabric app. Unit tests use a counts-only fixture (`src/test/model-rows.fixture.json`) that no app code imports.
- Connector ids in `rayfin/rayfin.yml` are placeholders in git. `scripts/ci/privacy_check.py` now fails any added line with a workspace, item or tenant id.
- Redeployed to the existing item. Live proof in the deployed app: 32.5 s from page open to data on screen (includes sign-in redirect), then the four number checks PASS.
- Not changed: the local demo `apps/bundle-explorer` and script `scripts/09_app/03_bundle_snapshot_readonly.py` (they feed the local demo). The architecture diagram is redrawn by the owner's other session.
