"""
07_live_spike_dax_check_readonly.py
What:     Runs one .dax file against sm_dwh_sales through executeQueries and prints rows and seconds.
Needs:    Azure CLI signed in; env FABRIC_WORKSPACE_ID and FABRIC_MODEL_ID (set in the shell, never in a file).
Run:      python scripts/09_app/07_live_spike_dax_check_readonly.py apps/bundle-explorer-live-spike/src/queries/spike/q1_totals_2013.dax
Expected: rows as dicts and the elapsed time.
"""
import json, os, subprocess, sys, time, urllib.request

WS = os.environ["FABRIC_WORKSPACE_ID"]
SM = os.environ["FABRIC_MODEL_ID"]
URL = f"https://api.powerbi.com/v1.0/myorg/groups/{WS}/datasets/{SM}/executeQueries"
tok = subprocess.run(["az.cmd", "account", "get-access-token", "--resource", "https://analysis.windows.net/powerbi/api",
                      "--query", "accessToken", "-o", "tsv"], capture_output=True, text=True, check=True).stdout.strip()
dax = open(sys.argv[1], encoding="utf-8").read()
body = json.dumps({"queries": [{"query": dax}], "serializerSettings": {"includeNulls": True}}).encode()
req = urllib.request.Request(URL, data=body, method="POST", headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"})
t = time.time()
try:
    with urllib.request.urlopen(req) as r:
        res = json.load(r)
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read().decode()[:1500]); sys.exit(1)
rows = res["results"][0]["tables"][0].get("rows", [])
print(f"{len(rows)} rows in {time.time()-t:.2f}s")
for r in rows[:20]:
    print(r)
