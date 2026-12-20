# Rubric: what an end-to-end Fabric portfolio project must show

Status: draft by Claude, 2026-12-20, from general practice [inferred]. Not agreed. A Terra critique and a repo inventory test it. Saidev locks it.
Reader: a hiring manager or a senior data engineer who gives the repo 5 minutes, then a deeper look if the first 5 minutes work.

Each item is NON-NEGOTIABLE (N) or STRONG (S). N means a missing item makes the project look unfinished. S means it lifts the project above copied course work.

## A. Front door (first 5 minutes)
- A1 (N) README that answers in order: what it is, why it matters, the result in numbers, one picture, how to read the repo.
- A2 (N) One architecture page for the whole project: source, layers, model, report, app, orchestration, and where the checks run.
- A3 (N) One outcome line with numbers (rows per layer, checks passed, run time, report and app screenshots).
- A4 (S) A "what I would do next" and "known limits" section, honest and short.

## B. It runs (proof)
- B1 (N) Pipeline run history and one failed-run drill with its alert.
- B2 (N) Row counts per layer and reconciliation: gold totals match source totals, with the query and the result saved.
- B3 (N) Data quality checks per layer, results saved in a table and shown as a screenshot.
- B4 (N) A schedule or trigger, and a refresh of the model after the load.
- B5 (S) Rerun safety: running the load twice gives the same result (idempotent), shown by a test.
- B6 (S) A rebuild-from-raw drill.

## C. Data engineering design
- C1 (N) Layer rules written down: what bronze, silver and gold each do, grain of each fact, keys, naming.
- C2 (N) Source profiling with findings that changed a design decision.
- C3 (N) A data dictionary or contract for gold tables.
- C4 (S) Slowly changing data or late data handled, or stated as out of scope with a reason.
- C5 (S) Cost and capacity note: size of capacity, what the run costs or consumes.

## D. Model, report, app
- D1 (N) Semantic model with a measure list, relationships and a stated grain, checked against gold.
- D2 (N) Report with a business question per page, screenshots, and numbers that tie back to the model.
- D3 (N) The app reads the same semantic model as the report (one source of truth), or the repo states why not.
- D4 (N) Security statement: who can see what, how roles work, what is demo and what is real.
- D5 (S) Accessibility and load-time notes for the report and the app.

## E. Engineering hygiene
- E1 (N) Clean git history on the public branch, small commits with clear subjects, pull requests with descriptions.
- E2 (N) Tests you can run with one command, and the pass result quoted in the README.
- E3 (N) No secrets, no tenant or workspace ids, no personal data, no employer or client names, scanned on the full history.
- E4 (N) Config example file and a setup page: what a stranger needs to rebuild this.
- E5 (S) A basic automatic check on each pull request (lint, tests, secret scan).
- E6 (S) Fabric item definitions kept in git (Git integration) so the build is reproducible.
- E7 (N) A licence file and a "learning project, public sample data" statement.

## F. Decisions and trade-offs
- F1 (N) Decision log with date, options compared, reason, and what would change the pick.
- F2 (S) Failure and lessons log that shows real mistakes and fixes.

## G. AI-built differentiator (the process)
- G1 (N) A process repo or section: briefs, the brief gate, independent reviews, model split, token and time notes.
- G2 (S) Evals or checks that run on a schedule, with a result.
- G3 (S) Cost per build recorded.
- G4 (N) Honest labels: which parts AI wrote, which parts a human decided and checked.

## H. Showcase
- H1 (N) A site (GitHub Pages) built from screenshots only, never the real workspace, with the architecture page and process page linked.
- H2 (N) Every link and command tested; opened and checked at 1366 px wide with no sideways scroll.
- H3 (S) Two LinkedIn posts and a profile line that point to the site.
- H4 (N) Before the first public push: history scan, employment agreement check (Saidev's own action), humanizer on all prose.
