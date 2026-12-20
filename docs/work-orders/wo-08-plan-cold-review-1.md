# Cold review 1 of docs/step8_plan.md (Codex, read-only, empty folder, no project context), 2026-12-14

**Verdict: GAPS**

The plan sets useful evidence rules and acknowledges several limits. It still needs decisions and tighter pass criteria before its results can support all proposed claims.

1. **The expected alert content is unresolved.** Check 8 can pass while failed-step or error details are missing, even though the review goal may require them. This could turn an unmet requirement into a passing result. **Fix:** Have the owner decide the required content and destination before execution; make missing required content a failure.

2. **Check 7 does not establish the effects of a failed load on warehouse data.** It calls for a separate rollback check but provides no procedure, expected state or evidence for one. A skipped refresh does not show whether earlier writes persisted. **Fix:** Define before-and-after table or transaction-boundary checks for the chosen fault, or explicitly exclude warehouse rollback from the claim.

3. **The rerun test cannot establish general idempotence.** Equal counts and aggregates can conceal changed or duplicated rows, and content fingerprints are only required “where feasible.” **Fix:** Require a defined row-level comparison or key-based fingerprint for applicable tables; otherwise limit the verdict to stability of the recorded counts and aggregates.

4. **The “independent” data baseline may reuse the implementation’s logic.** Check 2 derives expectations from transformation and loader SQL without specifying an independently calculated comparison. The same defect could appear in both the load and the expected result. **Fix:** Define independently computed source-to-target totals and reconciliation rules, including deduplication, rejects and unknown members.

5. **Landing evidence is not explicitly repeated for both reruns.** Check 4 requires the same pinned files, while check 1 describes inventory for a selected run. Equal inputs are therefore a precondition without a stated verification for each run. **Fix:** Capture and compare the actual input fingerprints and landing mappings for both run IDs before comparing outputs.

6. **Quality-check completeness is underspecified.** Check 3 says “all checks present” and “latest successful matching attempts” without defining the expected check list, how retries are selected, or how duplicate and stale results are handled. **Fix:** Record the expected check names per layer and bind each result to the selected run and load attempt, with explicit treatment of missing or duplicate records.

7. **The report check does not define its sample precisely.** It refers to states and formulas in another proof and asks to check both pages, but does not identify which values and visuals must be compared on each page. This leaves room to overstate report parity. **Fix:** List the required page, filter state, measure and expected SQL comparison in the plan, and state that unchecked chart marks remain unproven.

8. **The execution order leaves state changes undercontrolled.** The report may be reviewed during preparation, then checked again after the reruns; a later failure recovery and scheduled run can change the final state. **Fix:** Bind each evidence item to a specific run, refresh and input fingerprint, and specify which checks must be repeated after recovery or the scheduled run.

9. **The owner and stop rules are incomplete for ordinary failures.** The plan says to investigate exceptions and stop on unexpected drill effects, but does not assign a decision owner or say whether later checks continue after a failed reconciliation or refresh. **Fix:** Name the person who resolves each exception and require dependent checks to stop until the baseline, load and refresh pass.

10. **The security review depends on an undefined sensitive-data inventory.** Check 10 searches for known names, IDs and credential patterns, but the plan does not say who supplies those patterns or where raw output is held securely. **Fix:** Have the owner define the restricted terms and IDs, approved temporary storage, reviewer and disposal procedure before capture.

11. **The write-up outline can overstate coverage if checks are blocked or deferred.** Its first claim says source-to-report execution works, although landing fingerprints, report samples or other required checks may remain blocked. **Fix:** Make each proposed claim conditional on its supporting checks passing; otherwise describe the observed subset and the gap beside it.

**Cannot judge from the plan alone:** whether the named scripts, queries, permissions and demo environment actually support the assigned actors; whether the SQL rules and expected check sets are correct; whether the historical proof supports its descriptions; whether the chosen failure fixture can be isolated safely; and whether the explicitly excluded coverage meets the project’s acceptance requirements.
