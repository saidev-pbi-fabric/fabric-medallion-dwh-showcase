# What: prints the input the two alert steps received in one run (the text actually sent). Read only.
# Prereq: az login done.
# Run: py scripts/07_orchestration/17_show_alert_input_readonly.py <run_id>
# Output: one line per alert step with its input JSON.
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
for a in [x for x in d.get("value", []) if "Alert" in x.get("activityName","")]:
    print(a["activityName"], json.dumps(a.get("input"))[:1500])
