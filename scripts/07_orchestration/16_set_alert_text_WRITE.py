# What: sets the alert text on AlertTeams and AlertOutlook: failed step name, error text, run id, time, run link.
#       "apply" saves the current text to a backup first. "revert" puts the saved text back.
# Prereq: az login done. Both alert steps exist. Unverified: the "?" safe-access in the expressions and the run link format
#       are tested by a forced failure (script 11), not assumed.
# Run: py scripts/07_orchestration/16_set_alert_text_WRITE.py apply|revert
# Output: the stored Teams content read back from the live pipeline.
import base64, json, os, subprocess, sys, time, urllib.request

if len(sys.argv) != 2 or sys.argv[1] not in ("apply", "revert"):
    raise SystemExit("usage: 16_set_alert_text_WRITE.py apply|revert")
W = "<WORKSPACE_ID>"
P = "<PIPELINE_ID>"
BACKUP = os.path.join(os.environ["TEMP"], "dwh_step7_alert_text_backup.json")
tok = subprocess.run(["az", "account", "get-access-token", "--resource", "https://api.fabric.microsoft.com",
                      "--query", "accessToken", "-o", "tsv"], capture_output=True, text=True, shell=True).stdout.strip()
H = {"Authorization": f"Bearer {tok}", "Content-Type": "application/json"}
B = f"https://api.fabric.microsoft.com/v1/workspaces/{W}/items/{P}"

def call(url, method="GET", body=None):
    data = json.dumps(body).encode() if body is not None else (b"" if method == "POST" else None)
    return urllib.request.urlopen(urllib.request.Request(url, method=method, headers=H, data=data))

def wait(r):
    if r.status != 202:
        return r
    loc = r.headers["Location"]
    for _ in range(40):
        time.sleep(2)
        if json.load(call(loc)).get("status") == "Succeeded":
            return call(loc + "/result")
    raise SystemExit("timeout")

STEPS = ["LookupLoadConfig", "LandSourceFiles", "LoadBronze", "CheckBronze", "LoadSilver",
         "CheckSilver", "LoadGold", "CheckGold", "RefreshModel"]
failed = "@{concat(" + ",".join(f"if(equals(activity('{s}')?.Status,'Failed'),'{s} ','')" for s in STEPS) + ")}"
err = "@{coalesce(" + ",".join(f"activity('{s}')?.error?.message" for s in STEPS) + ",'no error text')}"
link = f"https://app.fabric.microsoft.com/workloads/data-pipeline/monitoring/workspaces/{W}/pipelines/{P}/@{{pipeline().RunId}}?experience=data-factory"
html = (f"<p>Pipeline pl_dwh_full_load did not finish.</p><p>Failed step: {failed}</p><p>Error: {err}</p>"
        f"<p>Run id: @{{pipeline().RunId}}. Time: @{{utcnow()}}.</p><p><a href=\"{link}\">Open this run</a></p>")

d = json.load(wait(call(B + "/getDefinition", "POST")))["definition"]
for p in d["parts"]:
    if p["path"] != "pipeline-content.json":
        continue
    doc = json.loads(base64.b64decode(p["payload"]))
    acts = {a["name"]: a for a in doc["properties"]["activities"]}
    t, o = acts["Alert Teams"]["typeProperties"], acts["AlertOutlook"]["typeProperties"]
    if sys.argv[1] == "apply":
        if os.path.exists(BACKUP):
            raise SystemExit("backup exists: run revert first")
        json.dump({"teams": t["content"], "outlook": o["body"]}, open(BACKUP, "w"))
        t["content"], o["body"] = html, html
    else:
        b = json.load(open(BACKUP))
        t["content"], o["body"] = b["teams"], b["outlook"]
    p["payload"] = base64.b64encode(json.dumps(doc).encode()).decode()
wait(call(B + "/updateDefinition", "POST", {"definition": d}))
if sys.argv[1] == "revert":
    os.remove(BACKUP)
d2 = json.load(wait(call(B + "/getDefinition", "POST")))["definition"]
doc2 = json.loads(base64.b64decode(next(p for p in d2["parts"] if p["path"] == "pipeline-content.json")["payload"]))
print(next(a for a in doc2["properties"]["activities"] if a["name"] == "Alert Teams")["typeProperties"]["content"][:400])
