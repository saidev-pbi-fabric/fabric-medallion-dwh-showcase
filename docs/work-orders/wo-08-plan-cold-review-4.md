# Cold review 4 of docs/step8_plan.md (Codex, read-only, empty folder, no project context), 2026-12-14. After revision 3. Not yet acted on.

**Verdict: GAPS**

1. **The drill order conflicts with check 7’s pass rule.** The run order says to perform check 7 before restoring the source and starting recovery, but check 7 cannot pass until restoration and recovery are evidenced. The general stop rule also stops dependent checks when a check is BLOCKED.  
   **Fix:** Split check 7 into a failure-capture stage and a restoration-and-recovery stage. State that it remains in progress until both are complete, and explicitly permit the recovery run after the failure stage meets its conditions.

2. **The schedule decision is ambiguous.** Owner answer 10 says both to observe the scheduled run and that Saidev does not want to wait for it. The run order makes observation conditional on whether Saidev wants to wait, but does not record which decision applies.  
   **Fix:** Record a single decision: observe the next scheduled run for full completion, or defer it and close PARTIAL.

3. **Alert field comparisons lack a complete pass rule.** Check 8 says to compare the alert’s error and time with the run history, but does not say what match is required or what time difference is acceptable. Two reviewers could reach different verdicts from the same alert.  
   **Fix:** Define the error comparison, including how it relates to check 7’s approved identifier, and a specific time tolerance and time-zone treatment.

4. **Scratch deletion has no named actor.** Check 10 requires deletion confirmation, but assigns deletion to “the custodian” without identifying that person or requiring one to be assigned before capture.  
   **Fix:** Name the custodian or make Saidev’s assignment of an authorized custodian a readiness prerequisite.

5. **The fallback is not fully reconciled with the check dependencies.** The smallest PARTIAL fallback omits check 4, while check 4 says to stop checks 5 and 6 for a failed or blocked final run. The plan does not explicitly distinguish a deferred check 4 from a blocked one in that instruction.  
   **Fix:** State whether checks 5 and 6 may proceed when check 4 is deliberately deferred, and retain the restriction on rerun claims.

**What I cannot judge from the plan alone:** whether the proposed fixture actually fails `LoadSilver`; whether the deployed pipeline, model and procedures match their repository definitions; whether the named actors have access; whether the independent baselines and SQL comparisons are feasible; and whether the evidence can be captured within the available windows. The plan appropriately makes those matters subject to pre-run verification or a BLOCKED result.
