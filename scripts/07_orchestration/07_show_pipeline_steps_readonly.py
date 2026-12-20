# What: reads the live pipeline definition and prints each step with its type, the step it waits for,
#       and the connection id of any step that has one. Read only.
# Prereq: az login done.
# Run: py scripts/07_orchestration/07_show_pipeline_steps_readonly.py
# Output: one line per step.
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
        s = json.load(call(loc))
        if s.get("status") == "Succeeded":
            break
    d = json.load(call(loc + "/result"))
else:
    d = json.load(r)
part = next(p for p in d["definition"]["parts"] if p["path"] == "pipeline-content.json")
doc = json.loads(base64.b64decode(part["payload"]))
for a in doc["properties"]["activities"]:
    dep = [x["activity"] for x in a.get("dependsOn", [])]
    conn = a.get("externalReferences", {}).get("connection")
    print(a["name"], "|", a["type"], "| after:", dep, "| connection:", conn)
