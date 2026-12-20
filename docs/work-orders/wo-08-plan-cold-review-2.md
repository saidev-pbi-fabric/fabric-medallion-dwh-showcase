# Cold review 2 of docs/step8_plan.md (Codex, read-only, empty folder, no project context), 2026-12-14

**Verdict: GAPS.** The plan has strong evidence and stop rules, but its execution order and completion criteria need clarification before it can reliably be carried out.

1. **The failure drill is both optional and required.** Order step 4 says to perform check 7 “if approved,” while completion requires all checks to pass. This leaves the team unable to finish if isolation is declined. **Fix:** Decide whether check 7 is required; if deferred, define the scope change and completion status explicitly.

2. **The prerequisite order is circular.** Check 1 stops checks 2–8 if blocked, while check 4 starts the runs whose inputs check 1 must inspect. Check 2 also stops checks 3–8, including check 4. This could prevent the runs needed to produce the evidence. **Fix:** Separate run initiation from check 4’s comparison verdict and define prerequisites per run.

3. **Raw-evidence disposal creates a dependency loop.** The plan requires disposal confirmation after sanitized evidence is accepted, but check 10 requires disposal confirmation to pass, and final acceptance follows review. This risks leaving publication blocked. **Fix:** Define who accepts sanitized artifacts before check 10, then dispose of raw captures and record confirmation.

4. **Schedule evidence lacks a complete input-verification step.** Check 9 requires the scheduled run’s fingerprint but does not say who captures its actual inputs and landing mappings, especially if it runs in a separate environment. A claimed fingerprint could therefore be unverified. **Fix:** Require check 1’s inventory for the scheduled run and name its operator and capture window.

5. **The required activity list is undefined.** Checks 4, 8 and 9 require “all required activities” to succeed without identifying the list or its authoritative source. A failed or omitted activity could be overlooked. **Fix:** Approve a versioned list from the deployed pipeline before execution, including conditional branches and expected skips.

6. **The failure expectation is ambiguous.** Check 7 says downstream activities “do not succeed,” which could include failed, skipped or absent activities; check 8 specifically requires refresh to be skipped. That makes the failure-path verdict open to interpretation. **Fix:** Specify the expected status of each downstream activity and alert for the chosen fixture.

7. **The plan may be difficult to finish in one window.** Two runs, an isolated drill, a scheduled observation, and potentially two full rounds of repeat checks are required, with no duration or access readiness estimate. The daily schedule also imposes a wait. **Fix:** Estimate run and review time, confirm operator availability, and agree on the final evidence run before scheduling work.

**Cannot judge from the plan alone:** whether the actors have the stated access, the referenced scripts and deployed definitions support the checks, the independent baselines are feasible, the demo can reproduce the required visuals and alerts, or the chosen scope is sufficient for the project’s actual requirements.
