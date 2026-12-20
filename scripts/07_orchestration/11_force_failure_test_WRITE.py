# What: forced-failure test helper. "break" points LoadSilver at a procedure name that does not exist and saves
#       the original name; "run" starts the pipeline and prints the run id; "restore" puts the original name back.
# Prereq: az login done. Run "break", then "run", then (after the run ends) "restore".
# Run: py scripts/07_orchestration/11_force_failure_test_WRITE.py break|run|restore
# Output: the step name now stored, or the run id.
import base64, json, subprocess, sys, time, urllib.request, os

W = "<WORKSPACE_ID>"
P = "<PIPELINE_ID>"
BACKUP = os.path.join(os.environ["TEMP"], "dwh_step7_loadsilver_original.txt")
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

def set_proc(fn):
    d = json.load(wait(call(B + "/getDefinition", "POST")))["definition"]
    for p in d["parts"]:
        if p["path"] == "pipeline-content.json":
            doc = json.loads(base64.b64decode(p["payload"]))
            a = next(x for x in doc["properties"]["activities"] if x["name"] == "LoadSilver")
            tp = a["typeProperties"]
            cur = tp["storedProcedureName"]
            new = fn(cur)
            tp["storedProcedureName"] = new
            p["payload"] = base64.b64encode(json.dumps(doc).encode()).decode()
    wait(call(B + "/updateDefinition", "POST", {"definition": d}))
    return new

mode = sys.argv[1]
if mode == "break":
    def f(cur):
        if os.path.exists(BACKUP) and json.loads(open(BACKUP).read()) != cur:
            raise SystemExit("backup differs from live: LoadSilver may already be broken, run restore first")
        open(BACKUP, "w").write(json.dumps(cur))
        return {"value": "silver.load_silver_FORCED_FAIL_TEST", "type": "Expression"} if isinstance(cur, dict) else "silver.load_silver_FORCED_FAIL_TEST"
    print("LoadSilver now:", set_proc(f), "| original saved:", open(BACKUP).read())
elif mode == "restore":
    print("LoadSilver now:", set_proc(lambda cur: json.loads(open(BACKUP).read())))
    os.remove(BACKUP)  # restore finished: allow the next break
elif mode == "run":
    r = call(B + "/jobs/instances?jobType=Pipeline", "POST", {})
    print("started, status", r.status, "| location:", r.headers.get("Location"))
