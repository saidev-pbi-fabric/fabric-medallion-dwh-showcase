# Step 7/8 Orchestration: design sheet (built and proven 2026-12-14)

> STATUS 2026-12-14: BUILT AND PROVEN. The pipeline now has 11 steps: the 4 below, then LoadSilver, CheckSilver, LoadGold, CheckGold, RefreshModel, AlertTeams, AlertOutlook. Good run and forced-failure run are in `docs/proofs/07_orchestration/README.md`. The daily 03:15 Eastern schedule exists. The sections below are the design as agreed on 2026-12-13 and keep the "not yet built" wording as history.


Fills the "to design" lines in CONTEXT.md. One item is agreed per turn. No build until Saidev says yes.

## Live state (read 2026-12-13, pipeline definition read through the Fabric API)
Pipeline pl_dwh_full_load has 4 steps: LookupLoadConfig > LandSourceFiles (loop with a copy) > LoadBronze > CheckBronze.
Silver and gold procedures exist in sql/04_silver/ and sql/05_gold/ but are not pipeline steps yet.

## Agreed
1. Steps and order (2026-12-13, Saidev: "Yes, agreed"): keep the 4 built steps, then add
   LoadSilver > CheckSilver > LoadGold > CheckGold > RefreshModel > alerts.
   Gold checks are their own procedure and their own step after the gold load. Silver and gold checks stop the run on a critical fail, so the model refresh does not run and the report keeps the last good data.
2. Alert (2026-12-13, Saidev: "Yes, agreed"): a Teams message and an Outlook email, on failure only. Content: failed step, error text, run time. No success message. Each needs a sign-in connection that Saidev creates once. Teams step limits are to be checked on Microsoft Learn before the build.

3. Failure handling (2026-12-13, Saidev: "Yes, agreed"): one link from the last step (RefreshModel) to both alerts, on "Failed" or "Skipped". A failed step makes every later step skip, so this catches a failure anywhere. The message carries the run link, not the failed step name. Rejected: a parent pipeline that passes the exact error (adds a second pipeline). Pattern to be confirmed on Microsoft Learn before the build.

Build method (2026-12-13, Saidev: "I want to build the steps on the fabric data factory pipeline while u guide so I can get the hang of the activity and UI"): Saidev adds the steps in the Fabric UI. Claude guides one step at a time and reads the pipeline back live after each step. Codex does not build the pipeline steps.

4. Schedule (2026-12-13, Saidev first said "Yes, 06:00 daily", then asked for an off-hours time and said "we use ET"): one run a day at 03:15 Eastern Time (proposed by Claude, no other schedule found in the workspace [live]). Saidev agreed on 2026-12-13: "Yes, 03:15 ET is fine, go ahead". The schedule was created on 2026-12-14 after the good run passed (script 12, read back live).
5. Proof (Claude's choice, Saidev left it open): exported definition at fabric/pipelines/pl_dwh_full_load.pipeline-content.json. Run proof in docs/proofs/07_orchestration/ (one passed run, one forced failure with both alerts), image plus README text.

All "to design" lines are filled.

## Later list (after the pipeline runs end to end, not built now)
- Weekly success summary.
- Retry on the copy step.
