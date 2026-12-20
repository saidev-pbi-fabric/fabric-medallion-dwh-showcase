# What: prints the status, timing and error of every step of one pipeline run. Read only.
# Prereq: az login done.
# Run: py scripts/07_orchestration/08_show_run_steps_readonly.py <run_id>
# Output: one line per step (name, type, status, start, end, error text if any), then one RUN STATUS line for the whole run.
import datetime, json, subprocess, sys, urllib.request

W = "<WORKSPACE_ID>"
run = sys.argv[1]
tok = subprocess.run(["az", "account", "get-access-token", "--resource", "https://api.fabric.microsoft.com",
                      "--query", "accessToken", "-o", "tsv"], capture_output=True, text=True, shell=True).stdout.strip()
body = json.dumps({"filters": [], "orderBy": [{"orderBy": "ActivityRunStart", "order": "ASC"}],
                   "lastUpdatedAfter": (datetime.datetime.utcnow() - datetime.timedelta(days=30)).strftime("%Y-%m-%dT%H:%M:%SZ"), "lastUpdatedBefore": (datetime.datetime.utcnow() + datetime.timedelta(days=1)).strftime("%Y-%m-%dT%H:%M:%SZ")}).encode()
req = urllib.request.Request(
    f"https://api.fabric.microsoft.com/v1/workspaces/{W}/datapipelines/pipelineruns/{run}/queryactivityruns",
    data=body, method="POST", headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"})
d = json.load(urllib.request.urlopen(req))
for a in d.get("value", d if isinstance(d, list) else []):
    err = (a.get("error") or {}).get("message", "")
    print(a.get("activityName"), "|", a.get("activityType"), "|", a.get("status"), "|",
          str(a.get("activityRunStart"))[:19], "|", str(a.get("activityRunEnd"))[:19], "|", err[:300])
# Whole-run status (job instance) for the same run id.
P = "<PIPELINE_ID>"
j = json.load(urllib.request.urlopen(urllib.request.Request(
    f"https://api.fabric.microsoft.com/v1/workspaces/{W}/items/{P}/jobs/instances/{run}",
    headers={"Authorization": f"Bearer {tok}"})))
print("RUN STATUS:", j.get("status"), "| start:", str(j.get("startTimeUtc"))[:19], "| end:", str(j.get("endTimeUtc"))[:19])
