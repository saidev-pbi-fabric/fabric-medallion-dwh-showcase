"""
08_live_journeys_parity_readonly.py
What:     Runs a journeys DAX file against sm_dwh_sales (executeQueries, read only) and compares every row with the
          journeys rows in snapshot.json. Counts only. Prints seconds, row counts and the first mismatches.
Needs:    Azure CLI signed in; env FABRIC_WORKSPACE_ID and FABRIC_MODEL_ID (set in the shell, never in a file).
Run:      python scripts/09_app/08_live_journeys_parity_readonly.py <journeys.dax> <snapshot.json>
Expected: "rows live 313 snapshot 313", "mismatched rows 0", then "PARITY PASS".
"""
import json, os, subprocess, sys, time, urllib.request

WS, SM = os.environ["FABRIC_WORKSPACE_ID"], os.environ["FABRIC_MODEL_ID"]
URL = f"https://api.powerbi.com/v1.0/myorg/groups/{WS}/datasets/{SM}/executeQueries"
tok = subprocess.run(["az.cmd", "account", "get-access-token", "--resource", "https://analysis.windows.net/powerbi/api",
                      "--query", "accessToken", "-o", "tsv"], capture_output=True, text=True, check=True).stdout.strip()
body = json.dumps({"queries": [{"query": open(sys.argv[1], encoding="utf-8").read()}], "serializerSettings": {"includeNulls": True}}).encode()
req = urllib.request.Request(URL, data=body, method="POST", headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"})
t = time.time()
try:
    with urllib.request.urlopen(req) as r:
        rows = json.load(r)["results"][0]["tables"][0].get("rows", [])
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read().decode()[:800]); sys.exit(1)
print(f"query seconds {time.time()-t:.1f}")
FIELDS = ["buyers", "came_back", "later_bike"] + [f"{p}{w}" for w in (30, 60, 90, 180) for p in ("eligible", "back")]
live = {}
for r in rows:
    g = {k.strip("[]").split("[")[-1].rstrip("]"): v for k, v in r.items()}
    live[(str(g["fy"]), g["co"], g["kind"], g["k1"], g["k2"] or "")] = {f: g[f] for f in FIELDS}
snap = {}
for j in json.load(open(sys.argv[2], encoding="utf-8"))["journeys"]:
    snap[(j["first_year"], j["country"], j["kind"], j["key1"], j["key2"] or "")] = {f: j.get(f, 0) for f in FIELDS}
print("rows live", len(live), "snapshot", len(snap))
bad = [k for k in sorted(set(live) | set(snap)) if live.get(k) != snap.get(k)]
print("mismatched rows", len(bad))
for k in bad[:5]:
    print(k, "live", live.get(k), "snap", snap.get(k))
print("PARITY PASS" if not bad else "PARITY FAIL")
