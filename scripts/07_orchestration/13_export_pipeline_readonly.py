# What: exports the live pipeline definition to fabric/pipelines/pl_dwh_full_load.pipeline-content.json.
# Prereq: az login done. Run from the repo root.
# Run: py scripts/07_orchestration/13_export_pipeline_readonly.py
# Output: the file path and the number of steps written. Reads Fabric only. Recipient, team and channel values are replaced with <redacted> (no employer names in the repo).
import base64, json, subprocess, time, urllib.request

W = "<WORKSPACE_ID>"
P = "<PIPELINE_ID>"
tok = subprocess.run(["az", "account", "get-access-token", "--resource", "https://api.fabric.microsoft.com",
                      "--query", "accessToken", "-o", "tsv"], capture_output=True, text=True, shell=True).stdout.strip()
H = {"Authorization": f"Bearer {tok}"}
def call(url, method="GET"):
    return urllib.request.urlopen(urllib.request.Request(url, method=method, headers=H, data=b"" if method == "POST" else None))
r = call(f"https://api.fabric.microsoft.com/v1/workspaces/{W}/items/{P}/getDefinition", "POST")
if r.status == 202:
    loc = r.headers["Location"]
    for _ in range(30):
        time.sleep(2)
        if json.load(call(loc)).get("status") == "Succeeded":
            break
    d = json.load(call(loc + "/result"))
else:
    d = json.load(r)
part = next(p for p in d["definition"]["parts"] if p["path"] == "pipeline-content.json")
doc = json.loads(base64.b64decode(part["payload"]))
for a in doc["properties"]["activities"]:
    tp = a.get("typeProperties", {})
    for k in ("to", "teamId", "channelId", "chatId"):
        if k in tp:
            tp[k] = "<redacted>"
out = "fabric/pipelines/pl_dwh_full_load.pipeline-content.json"
open(out, "w", encoding="utf-8").write(json.dumps(doc, indent=2))
print(out, len(doc["properties"]["activities"]), "steps")
