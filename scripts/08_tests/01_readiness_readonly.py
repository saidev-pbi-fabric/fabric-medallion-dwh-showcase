# What: Step 8 readiness check, read only. Lists the workspace items the checks need, the pipeline schedule
#       (GET only) and the last 10 pipeline runs with their duration, so we can plan the capture windows.
# Prereq: az login done. Nothing is written, started or changed.
# Run:    py scripts/08_tests/01_readiness_readonly.py
# Output: ITEMS (type and name), SCHEDULE (enabled, times, zone), RUNS (status, start, minutes), then a one line summary.
import datetime, json, subprocess, urllib.request

W = __import__("os").environ["FABRIC_WORKSPACE_ID"]  # set the workspace id in your shell, never in the repo
P = "<PIPELINE_ID>"   # pipeline pl_dwh_full_load
tok = subprocess.run(["az", "account", "get-access-token", "--resource", "https://api.fabric.microsoft.com",
                      "--query", "accessToken", "-o", "tsv"], capture_output=True, text=True, shell=True).stdout.strip()
H = {"Authorization": f"Bearer {tok}"}
B = f"https://api.fabric.microsoft.com/v1/workspaces/{W}"


def get(url):
    return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=H)))


want = {"DataPipeline", "Warehouse", "Lakehouse", "SemanticModel", "Report"}
items = get(f"{B}/items").get("value", [])
print("ITEMS")
found = set()
for i in sorted(items, key=lambda x: (x.get("type"), x.get("displayName"))):
    if i.get("type") in want:
        found.add(i["type"])
        print(" ", i["type"], "|", i["displayName"])
print("  missing types:", sorted(want - found) or "none")

print("SCHEDULE")
sch = get(f"{B}/items/{P}/jobs/Pipeline/schedules").get("value", [])
for s in sch:
    c = s.get("configuration", {})
    print("  enabled:", s.get("enabled"), "| type:", c.get("type"), "| times:", c.get("times"),
          "| zone:", c.get("localTimeZoneId"), "| start:", c.get("startDateTime"), "| end:", c.get("endDateTime"))
print("  schedule count:", len(sch))

print("RUNS (newest first, up to 10)")
runs = get(f"{B}/items/{P}/jobs/instances").get("value", [])
runs = sorted(runs, key=lambda r: r.get("startTimeUtc") or "", reverse=True)[:10]
for r in runs:
    s, e = r.get("startTimeUtc"), r.get("endTimeUtc")
    mins = ""
    if s and e:
        d = datetime.datetime.fromisoformat(e[:19]) - datetime.datetime.fromisoformat(s[:19])
        mins = f"{d.total_seconds() / 60:.1f} min"
    print(" ", r.get("id"), "|", r.get("status"), "|", r.get("invokeType"), "|", str(s)[:19], "|", mins)
print("SUMMARY: items ok =", not (want - found), "| schedules =", len(sch), "| runs listed =", len(runs))
