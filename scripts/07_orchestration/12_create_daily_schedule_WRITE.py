# What: creates the daily 03:15 Eastern Time schedule on pl_dwh_full_load, then lists the schedules back.
# Prereq: az login done. The good end-to-end run passed. No schedule exists yet (the script refuses to add a second).
# Run: py scripts/07_orchestration/12_create_daily_schedule_WRITE.py
# Output: the created schedule and the list read back from Fabric.
import json, subprocess, urllib.request

W = "<WORKSPACE_ID>"
P = "<PIPELINE_ID>"
tok = subprocess.run(["az", "account", "get-access-token", "--resource", "https://api.fabric.microsoft.com",
                      "--query", "accessToken", "-o", "tsv"], capture_output=True, text=True, shell=True).stdout.strip()
H = {"Authorization": f"Bearer {tok}", "Content-Type": "application/json"}
U = f"https://api.fabric.microsoft.com/v1/workspaces/{W}/items/{P}/jobs/Pipeline/schedules"

def call(method, body=None):
    data = json.dumps(body).encode() if body is not None else None
    return json.load(urllib.request.urlopen(urllib.request.Request(U, method=method, headers=H, data=data)))

if call("GET").get("value"):
    raise SystemExit("a schedule already exists: not adding a second")
body = {"enabled": True, "configuration": {"type": "Daily", "startDateTime": "2026-12-14T00:00:00",
        "endDateTime": "2027-12-14T00:00:00", "localTimeZoneId": "Eastern Standard Time", "times": ["03:15"]}}
print("created:", json.dumps(call("POST", body)))
print("read back:", json.dumps(call("GET")))
