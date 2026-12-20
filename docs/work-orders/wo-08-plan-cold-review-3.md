# Cold review 3 of docs/step8_plan.md (Codex, read-only, empty folder, no project context), 2026-12-14. Not yet acted on: fix these five before the first Step 8 run.

**Verdict: GAPS**

1. **Model test coverage is undefined.** Check 5 requires “each selected model measure” to match SQL, but never specifies who selects measures, how many, or which filters are required. A trivial selection could pass. **Fix:** Approve and record the exact measure-and-filter matrix before testing, including any exclusions.

2. **Bronze warnings can pass without an expected value.** Check 3 permits warning values to be “observed and explained,” so an unexpected count could be rationalized after the run. **Fix:** Set an independently calculated expected value or an approved acceptance rule for each warning before execution; block warnings without one.

3. **The failure test’s expected error may be hard to establish without running it.** Check 7 requires the exact error to be established in advance from loader settings and the fixture. The plan does not say what evidence is sufficient if the platform generates the error at runtime. **Fix:** Define an acceptable pre-run basis for the expected failure, such as a documented error condition and stable error identifier, and specify how variable message text will be judged.

4. **The final publication scan has an ambiguous boundary.** Check 10 requires every intended file to be scanned, while its own scan evidence and README must also be produced. The plan does not say how those final records are included in the reviewed publication set. **Fix:** Freeze the publication inventory, create the scan record, then review and scan the final record and README before sign-off.

5. **The full plan may take longer than its estimate suggests.** Two sequential runs, state-sensitive captures, an isolated failure and recovery, a daily schedule observation, and multiple approvals all depend on operator availability. The estimate excludes several of those durations. **Fix:** Before committing, record recent run times, capture windows, approval availability, and a separate estimate for the drill and recovery. The proposed partial scope is a reasonable fallback.

**Cannot judge from the plan alone:** whether the named scripts and actors have the required access and capabilities; whether the activity and quality contracts match the deployed system; whether the independent baselines and fixture are feasible; whether the sampled model and report coverage is sufficient for the project’s acceptance criteria; or whether the full scope can be completed within the available time.
