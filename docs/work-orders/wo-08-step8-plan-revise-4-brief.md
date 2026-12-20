# Work order: revise the Step 8 plan after cold review 4

Real project practice: build and review as a real project would. Where the course simplifies, say so in the plan.

Edit only `docs/step8_plan.md`. Do not run python or node interactively. Read `docs/work-orders/wo-08-plan-cold-review-4.md` (verdict GAPS, 5 findings) and the plan. Fix each finding, then append one line per finding to the "Review log" under a "Cold review 4" heading.

Decisions already made by Saidev (2026-12-14), use them as given:
- Finding 2 (schedule decision): record ONE decision. The next scheduled 03:15 Eastern run is observed for full completion. Saidev does not wait on it. Step 8 is recorded "PARTIAL: check 9 pending the scheduled run" until that run is captured and passes, and then becomes full. If Saidev later says he does not want the scheduled run observed, it closes PARTIAL with check 9 deferred. Remove the "if Saidev wants to wait" branch from the run order.
- Finding 4 (custodian): the custodian is Saidev. State it as a readiness prerequisite before any capture. Deletion needs Saidev's yes (already his answer 6).

How to fix the rest:
1. Check 7 split: stage 7a failure capture (the failed run and its alerts meet the activity contract) and stage 7b restoration and recovery (source restored, readback matches baseline, clean recovery run). Check 7 is "in progress" after 7a and passes only after 7b. The run order explicitly permits the recovery run after 7a conditions are met. A BLOCKED 7a stops 7b and dependent checks.
3. Check 8 alert comparison: define the error match (same stable identifier as check 7's approved identifier; message text is judged by the check 7 variable-text rule) and a specific time tolerance and time-zone treatment between the alert time and the run's recorded time. Propose the tolerance as 5 minutes, same as the schedule tolerance, and state the time zone used (Eastern, with the UTC offset recorded).
5. Fallback and check 4: state that when check 4 (rerun stability) is deliberately DEFERRED under the PARTIAL fallback, checks 5 and 6 may proceed on the single clean run, the rerun claim stays excluded, and a deferred check 4 is not treated as a blocked or failed one.

Hard rules: no em dashes, no invented numbers, no employer names, no Teams chat member names. Touch no other file. Finish with a short handoff: what changed, what stays open.
