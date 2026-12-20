# Work order: revise the Step 8 plan after cold review 3 and the owner's answers

Real project practice: build and review as a real project would. Where the course simplifies, say so in the plan.

Edit only `docs/step8_plan.md`. Do not run python or node interactively. Read `docs/work-orders/wo-08-plan-cold-review-3.md` (verdict GAPS, 5 findings; reviews 1 and 2 are already fixed in the plan) and the plan. For each finding, change the plan to fix it, or write why it is a named scope decision. Then append one line per finding to the "Review log" section: fixed, scoped out (with the owner question number) or disputed (with reason).

Owner answers (Saidev, 2026-12-14). Replace each open owner question with its answer, dated, and keep the checks consistent with them:
1. the learning workspace stays the build workspace. Screenshots only for any showcase.
2. Bad-file drill: a test copy of one source file with a broken column, `LoadSilver` should fail. Claude may create and restore the copy.
3. Scheduled start passes within 5 minutes of 03:15 Eastern. No daylight-saving test now, recorded as out of scope.
4. Alerts go to the private test group chat (Teams) and to Saidev's email. The failure run link must open on desktop only. Mobile is out of scope.
5. In scope: landing row counts and model relationship integrity. Out of scope: Fabric access controls (single-user learning project), recorded as a limit.
6. Claude builds the restricted-term scan list from the project's known ids and common secret patterns. Saidev reviews proof files before any showcase. Temporary files stay in the project scratch folder until Step 8 closes, then are deleted with Saidev's yes.
7. Stable counts and aggregates are enough. Row-level comparison is out of scope, recorded as a limit.
8. Warehouse rollback is not required. Only the test copy of the source file is restored. The plan makes no rollback claim.
9. Deferring check 7 (bad-file drill) and the failure part of check 8 is approved ONLY as a fallback if the test copy or fixture is unavailable, with status PARTIAL. Saidev owns the follow-up.
10. The FULL plan is the target, with PARTIAL as the fallback only. Run order: clean run 1, drill run, recovery run (must be clean), then the observed 03:15 scheduled run. Saidev does not want to wait on the 03:15 run: Step 8 closes as full after it, or as PARTIAL if it is not wanted. No pipeline change after clean run 1. The final evidence target is one fresh full run of `pl_dwh_full_load` in the learning workspace after the fixes. Replace the "smallest finishable version" as the proposed scope: keep it only as the PARTIAL fallback.

How to fix each finding:
1. Model coverage: add a measure-and-filter matrix section. Claude proposes it from the semantic model and report (name each measure, the filter states, the SQL comparison). Mark it "proposed, Saidev approves before testing". Do not invent measures: read them from the model definition files in the repo.
2. Bronze warnings: for each warning in check 3, require an independently calculated expected value or an approved acceptance rule before execution. A warning with neither blocks the check.
3. Expected error in the drill: define the acceptable pre-run basis: a documented error condition and a stable error identifier, with variable message text judged by a stated rule (match the identifier, not the full text).
4. Publication scan boundary: freeze the publication inventory, create the scan record, then review and scan the scan record and README before sign-off. State the order.
5. Time estimate: add a separate estimate for the drill and recovery, and the rule to record recent run times and approval availability before committing. Do not invent measured durations: mark them as planning estimates.

Hard rules: every check keeps an expected value with its source, a named actor who can run it (Codex has no `az` login and cannot call Fabric REST), a pass rule that cannot pass when evidence is missing, an evidence file path, a decision owner and a stop rule. No em dashes, no invented numbers, no employer names, no Teams chat member names. Touch no other file. Finish with a short handoff: what changed, what stays open.
