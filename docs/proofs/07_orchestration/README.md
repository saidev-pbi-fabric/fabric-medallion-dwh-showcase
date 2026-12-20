# Step 7 orchestration proof (2026-12-14 UTC)

Pipeline `pl_dwh_full_load` has 11 steps: lookup, file copy, bronze load and check, silver load and check, gold load and check, model refresh, and two failure alerts (Teams message, Office 365 email). Both alerts hang off RefreshModel on the links Failed and Skipped. Step results below come from the Fabric activity-run API (script 08). Screenshots of the Teams post and the email exist but are not stored here because they show a personal name and a team name.

## Run 1: good run, run id <RUN_ID>

| Step | Result |
|---|---|
| LookupLoadConfig, LandSourceFiles (copies) | Succeeded |
| LoadBronze, CheckBronze | Succeeded |
| LoadSilver, CheckSilver | Succeeded |
| LoadGold, CheckGold | Succeeded |
| RefreshModel | Succeeded (21 seconds) |
| AlertTeams, AlertOutlook | no record: neither alert ran |

Result: run status Completed [live, script 08 RUN STATUS line], no alert sent. Matches the design (alerts on failure only).

## Run 2: forced failure, run id <RUN_ID>

Test method: script 11 pointed LoadSilver at a procedure name that does not exist, ran the pipeline, then restored the real name `[silver].[load_silver]` (read back live).

| Step | Result |
|---|---|
| Lookup, copies, LoadBronze, CheckBronze | Succeeded |
| LoadSilver | Failed: "Could not find stored procedure 'silver.load_silver_FORCED_FAIL_TEST'" (SQL error 2812) |
| AlertTeams | Succeeded 04:13:03 to 04:13:08 UTC |
| AlertOutlook | Succeeded 04:13:03 to 04:13:08 UTC |

Result: both alerts sent. The whole-run status reads Completed too [live, script 08], because the alert steps at the end succeeded. In the Monitor view this run looks green even though LoadSilver failed. The alert messages and the step list are the failure signal. The owner confirmed both arrived, each showing the pipeline name, the run id and the time (told, 2026-12-14). The Teams post went to the General channel of one Team.

## Schedule

Daily at 03:15, time zone "Eastern Standard Time" (Fabric's Windows zone id, which follows daylight saving), start 2026-12-14, end 2027-12-14. Created by script 12 and read back from the API.

## Known limits

- Alert text (updated 2026-12-14, after the first proof): names the failed step, the error text, the run id, the time and a run link. Proven by a second forced failure (run 962f870b) [live]. The run link did not open from a mobile phone and is not yet confirmed on desktop.
- The Teams post goes to a private test group chat (the owner and 2 trusted people), switched 2026-12-14. Proven by forced failure run d3b6fbf6 (LoadSilver Failed, both alerts Succeeded) and a good run cd60a892 (all steps Succeeded, no alert). The owner confirmed the Teams message and the Outlook email arrived with the failed step, error text and run link [told, screenshot for Teams]. The run link opened on desktop for run 962f870b, not on a phone.
- A failure in LoadSilver skips the later steps, so the alerts still fire (shown in run 2).
- Because the alerts succeed, a run with a failed step still shows run status Completed. Read step results, not only the run status, when checking a run. Idea for later: a final step that fails the pipeline on purpose after the alerts, so the status turns red.
