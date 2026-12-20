# Brief 43: report validation runner and results page

Goal: one command checks that the numbers a Power BI report page shows match the warehouse, in several filter states, and writes a data file plus a readable HTML page. It must work for any report built on a semantic model: only the spec file changes. Process note: `docs/report-build/36_report_build_flow.md`. Lessons applied: `docs/report-build/lessons/LESSONS.md` rules 15 to 20.

Real project practice (Saidev, 2026-12-07): build and review as a real project would. Where the course simplifies, say so in the handoff.

Files you may create or edit: everything under `scripts/validate/` (new), and one line in `.gitignore`. Do not touch any other file. Do not edit `scripts/validate/specs/sales_review.spec.json` (numbers come from SQL, not from you).

Reuse, copy the working logic from: `scripts/06_report/48_read_rendered_states_readonly.js` (slicer clicks, reading card text) and `scripts/06_report/45_clip_check_readonly.js` (cut-off text check). Read both first.

## Do ALL parts, in order. Do not stop until every part is done.
1. `scripts/validate/format_values.js`: pure functions, no browser. `money_millions(16344878)` returns `$16.34M`; `integer(21287)` returns `21,287`; `money_whole(767.83)` returns `$768` (comma thousands, so 1787.16 returns `$1,787`); `change(now, prior)` returns the text `▲ 179.8%` when now/prior-1 is zero or more and `▼ 57.0%` when below zero (absolute value, one decimal). Export them.
2. `scripts/validate/selftest.js`: offline tests, no browser, no network. Test every format with at least the nine values in the table below, plus one test that a wrong number makes the compare function return FAIL. Print one line per test and the last line `SELFTEST: PASS (n of n)` or `SELFTEST: FAIL`. Exit 1 on any failure.
3. `scripts/validate/run_validation.js <spec path> <out folder>`: Playwright with Edge, same launch settings as script 48 (persistent profile `<local path>`, channel msedge, headless). Read the workspace id from `config.local.json` in the repo root. Behaviour, in this order:
   a. Open the report page named in the spec. Wait until at least 8 `visual-container` elements exist and the text of all of them is unchanged for 3 polls of 2 seconds (at most 60 seconds). If not reached, record FAIL "page not ready" and stop with exit 1.
   b. Read the two slicer restatements (`.slicer-restatement`, index from the spec). They must equal `start`. If not, record FAIL "start state wrong" and stop.
   c. For each state in the spec: run its `steps` (open the slicer with `.slicer-dropdown-menu` by index, click each option in `click` in order using `span.slicerText:visible` with an exact text match, close with Escape and a click at 5,5). Read the restatements again and compare with `expect_restatement`; a difference is a FAIL row for that state and you skip its card checks. Then wait for refresh: poll the card texts every 2 seconds until the text is the same for 3 polls (at most 60 seconds); never use one fixed wait. Read the four cards (a card text looks like `Sales $16.34M vs 2012 ▲ 179.8%`). Build the expected text from the spec values with the functions of part 1: value text, then `vs {year-1}`, then the change text. One row per card per part: value row and change row, each PASS or FAIL, with expected text and text on the page. Save a screenshot `<out>/state_<n>.png`.
   d. Run the clip check: start `node scripts/06_report/45_clip_check_readonly.js <report id> <page> <out>/clip` as a child process (use the `clip` window from the spec as the size arguments if script 45 accepts them, else leave its default 1175 x 700) and take its last line. `CLIP CHECK: PASS` is a PASS row; anything else is a FAIL row with that line.
   e. Write `<out>/results.json`: report, page, run time, start state, list of rows (state, card, kind, expected, actual, result), screenshots, clip line, overall result. Then call the renderer of part 4 to write `<out>/results.html`.
   f. Print the last line `VALIDATION: PASS (n of n)` or `VALIDATION: FAIL (k failed of n)`. Exit 0 on PASS, 1 otherwise.
4. `scripts/validate/render_results_html.js <results.json> <out.html>`: one self-contained page (inline CSS, no CDN, no web fonts, screenshots by relative path). Light theme, Segoe UI, 1366 px wide with no page-level horizontal scroll. Top: overall PASS or FAIL as a large badge, report name, page, run time. Then one section per state: a plain table with card, kind, expected, on the page, a green or red result badge, and the state screenshot. Failed rows come first in each section and the whole page opens on a list of failures if any. Last section: the clip check line. Also create `scripts/validate/fixtures/results_sample.json` (three states, one deliberate FAIL row) and run the renderer on it; the page must show the red failure. Add one line to `selftest.js` that runs the renderer on the fixture and checks the output file contains the text `FAIL` and `PASS`.
5. `scripts/validate/README.md`: what it checks (page numbers against SQL values in the spec, slicer states, cut-off text), how to run it, the spec fields explained in plain words, how to add a new report (copy the spec, change ids and numbers, run the SQL for each number), and the limits: chart marks are not compared; expected numbers are pasted from SQL, not queried by the script.
6. Add the line `validation_out/` to `.gitignore`.
7. Handoff `scripts/validate/HANDOFF.md`: for parts 1 to 6, done or the closest version and why; quote the last line of `selftest.js` (print the PASS line). Say plainly that the live run was not done.

## Rules
Edge cannot start in your sandbox (lesson 19): do not run `run_validation.js`. Claude runs the live check after your job. Never run bare python or bare node or any interactive program: write script files and run them by path with input closed. Do not commit. Do not add or change any exception, validator or check outside `scripts/validate/`. Do not use em dashes in any text. Every script starts with a header comment: what it does, what it needs, how to run, what it prints. If a rule here seems to conflict with another, stop and write "incomplete" with the reason in the handoff.

## Format table (the self-test must include these)
| Function | Input | Expected output |
|---|---|---|
| money_millions | 16344878 | $16.34M |
| money_millions | 5842231 | $5.84M |
| integer | 21287 | 21,287 |
| integer | 3269 | 3,269 |
| money_whole | 767.833795274110 | $768 |
| money_whole | 1787.161517283572 | $1,787 |
| change | 16344878, 5842231 | ▲ 179.8% |
| change | 767.833795274110, 1787.161517283572 | ▼ 57.0% |
| change | 7269, 865 | ▲ 740.3% |

## Review notes to apply before this brief is sent (Codex review of commit 679197c, 2026-12-13)
1. Refresh wait: after a slicer step, require proof that the filter took effect (the restatement matches) and that card text changed or a full 6 seconds passed with no change, before counting 3 stable polls.
2. Generic layout: the card ids and the 8-visual minimum come from the spec (`cards` list and a new `min_visuals` field), not fixed in the code.
3. Clip check child process: require exit code 0 and the PASS line.
4. Spec `sql` fields: store the full runnable query for each state, including sales per order, not a description.
