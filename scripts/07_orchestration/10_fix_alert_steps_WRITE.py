# What: fixes AlertOutlook in the live pipeline: link fires on Failed and Skipped, and subject and body
#       carry the failure text (same text as the Teams alert). Leaves the recipient and connection as they are.
# Prereq: az login done.
# Run: py scripts/07_orchestration/10_fix_alert_steps_WRITE.py
# Output: "updated" and the new link conditions read back from the live pipeline.
import base64, json, subprocess, time, urllib.request

W = "<WORKSPACE_ID>"
P = "<PIPELINE_ID>"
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
        s = json.load(call(loc))
        if s.get("status") == "Succeeded":
            return call(loc + "/result")
    raise SystemExit("timeout")

def get_def():
    return json.load(wait(call(B + "/getDefinition", "POST")))["definition"]

d = get_def()
for p in d["parts"]:
    if p["path"] == "pipeline-content.json":
        doc = json.loads(base64.b64decode(p["payload"]))
        a = next(x for x in doc["properties"]["activities"] if x["name"] == "AlertOutlook")
        a["dependsOn"] = [{"activity": "RefreshModel", "dependencyConditions": ["Failed", "Skipped"]}]
        a["typeProperties"]["subject"] = "pl_dwh_full_load FAILED"
        a["typeProperties"]["body"] = ("<p>Pipeline pl_dwh_full_load did not finish. Run id: @{pipeline().RunId}. "
                                       "Time: @{utcnow()}. Open the pipeline run history to see the failed step.</p>")
        p["payload"] = base64.b64encode(json.dumps(doc).encode()).decode()
wait(call(B + "/updateDefinition", "POST", {"definition": d}))
print("updated")
d2 = get_def()
doc2 = json.loads(base64.b64decode(next(p for p in d2["parts"] if p["path"] == "pipeline-content.json")["payload"]))
for a in doc2["properties"]["activities"][9:]:
    print(a["name"], a["dependsOn"][0]["dependencyConditions"], "|", a["typeProperties"].get("subject"))
