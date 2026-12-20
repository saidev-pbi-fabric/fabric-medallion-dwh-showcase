# Work order: write the Step 8 plan (tests and evidence). Plan only, build nothing.

Real project practice: build and review as a real project would. Where the course simplifies, say so in the plan.

## Goal
Write `docs/step8_plan.md`: a complete, checkable plan for Step 8/8 of the fabric-medallion-dwh project (Fabric medallion warehouse: bronze, silver, gold, semantic model, Sales Review report, pipeline `pl_dwh_full_load` with alerts and a 03:15 Eastern schedule). Step 8 = tests and evidence: row counts, check results, run history, screenshots, and the "evals and guardrails" write-up (see ROADMAP.md line for 8/8 and PLAN.md).

## Read first (repo, read only)
PLAN.md (section 7 decisions), ROADMAP.md, CONTEXT.md, REFERENCES.md, REVIEW-GOAL.md, docs/requirements.md, docs/proofs/ (all earlier proofs, so nothing is redone), scripts/07_orchestration/ (DESIGN.md, scripts 07, 08, 11 and the proof README in docs/proofs/07_orchestration/), the audit tables and check procedures under sql/, and the lessons log docs/report-build/lessons/LESSONS.md.

## What the plan must contain
1. Scope: what Step 8 proves and what it does not. Name what earlier steps already proved (link the proof file) so work is not repeated.
2. A numbered list of checks. For each: plain name, what it proves, how to run it (exact tool: warehouse SQL, Fabric REST, Playwright screenshot, repo script), the EXPECTED value and where it comes from (expected numbers only from SQL or the brief, never typed from memory), the pass rule, the evidence file and its path, and WHO can run it (Codex can run files and SQL scripts but has no `az` login, so Fabric REST and portal checks are marked "Claude" and screenshots of the signed-in portal are marked "Saidev or Claude").
3. Coverage matrix: layers (landing, bronze, silver, gold, model, report, pipeline, alerts, schedule) against test types (row count, duplicates and keys, referential integrity, measure values vs SQL, idempotent rerun, failure handling, run history, security and secrets scan). Mark any cell not covered and say why.
4. Failure and guardrail tests that were not done yet (for example: rerun the pipeline twice and prove row counts do not double; a bad input file; missing silver procedure already proven, say so).
5. The evals and guardrails write-up: outline only (what to claim, what proof backs each claim, honest limits).
6. Order of work, effort per item, which items run in parallel, and the stop rule (when Step 8 is done).
7. Risks and open questions as numbered questions for the owner. Do not decide them.
8. Evidence rules: no employer names, no secrets, no screenshots of the real workspace in the repo (showcase rule: screenshots only of the demo workspace and reviewed first), proofs saved as image plus README text under docs/proofs/08_tests/.

## Rules
- Style: plain short sentences, no em dashes, no invented numbers or tool names. If unsure, write "unknown, check X".
- Write only `docs/step8_plan.md`. Touch no other file. Do not run Fabric or git commands that write.
- Finish with a short handoff: what you read, what the plan assumes, what you could not check.
