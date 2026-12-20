"""
parity.py (live-snapshot parity, readonly)
What:     Runs the five live DAX files against sm_dwh_sales and compares each result with the matching table in
          snapshot.json (bike_orders, pairs, journeys, model_totals, model_totals_year). Counts only.
Needs:    Azure CLI signed in; env FABRIC_WORKSPACE_ID and FABRIC_MODEL_ID (set in the shell, never in a file).
Run:      python parity.py <folder with the .dax files> <snapshot.json>
Expected: per table "rows live N snapshot N, mismatched 0, PASS"; then "ALL PARITY PASS".
"""
import json, os, subprocess, sys, time, urllib.request, pathlib

WS, SM = os.environ["FABRIC_WORKSPACE_ID"], os.environ["FABRIC_MODEL_ID"]
URL = f"https://api.powerbi.com/v1.0/myorg/groups/{WS}/datasets/{SM}/executeQueries"
tok = subprocess.run(["az.cmd", "account", "get-access-token", "--resource", "https://analysis.windows.net/powerbi/api",
                      "--query", "accessToken", "-o", "tsv"], capture_output=True, text=True, check=True).stdout.strip()

def run(name):
    body = json.dumps({"queries": [{"query": (pathlib.Path(sys.argv[1]) / name).read_text(encoding="utf-8")}], "serializerSettings": {"includeNulls": True}}).encode()
    req = urllib.request.Request(URL, data=body, method="POST", headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"})
    t = time.time()
    try:
        with urllib.request.urlopen(req) as r:
            rows = json.load(r)["results"][0]["tables"][0].get("rows", [])
    except urllib.error.HTTPError as e:
        print(name, "HTTP", e.code, e.read().decode()[:600]); sys.exit(1)
    print(f"{name}: {len(rows)} rows, {time.time()-t:.1f}s")
    return [{k.split("[")[-1].rstrip("]"): v for k, v in r.items()} for r in rows]

snap = json.load(open(sys.argv[2], encoding="utf-8"))
JF = ["buyers", "came_back", "later_bike"] + [f"{p}{w}" for w in (30, 60, 90, 180) for p in ("eligible", "back")]
def n(v): return 0 if v is None else v
tables = {
  "bike_orders": (run("bike_orders.dax"), lambda g: ((str(g["Year"]), g["Country"], g["Subcategory"]), {"orders": g["orders"]}),
                  [((r["year"], r["country"], r["bike"]), {"orders": r["orders"]}) for r in snap["bike_orders"]]),
  "pairs": (run("pairs.dax"), lambda g: ((str(g["Year"]), g["Country"], g["bike"], g["addon"]), {"orders": g["orders"]}),
            [((r["year"], r["country"], r["bike"], r["addon"]), {"orders": r["orders"]}) for r in snap["pairs"]]),
  "journeys": (run("journeys.dax"), lambda g: ((str(g["fy"]), g["co"], g["kind"], g["k1"], g["k2"] or ""), {f: g[f] for f in JF}),
               [((j["first_year"], j["country"], j["kind"], j["key1"], j["key2"] or ""), {f: j.get(f, 0) for f in JF}) for j in snap["journeys"]]),
  "model_totals": (run("totals.dax"), lambda g: ((str(g["Year"]), g["Country"]), {"sales": n(g["Sales"]), "orders": n(g["Orders"]), "buyers": n(g["Buyers"]), "new_buyers": n(g["NewBuyers"])}),
                   [((str(r["year"]), r["country"]), {"sales": n(r["sales"]), "orders": n(r["orders"]), "buyers": n(r["buyers"]), "new_buyers": n(r["new_buyers"])}) for r in snap["model_totals"]]),
  "model_totals_year": (run("totals_year.dax"), lambda g: ((str(g["Year"]),), {"sales": n(g["Sales"]), "orders": n(g["Orders"]), "buyers": n(g["Buyers"]), "new_buyers": n(g["NewBuyers"])}),
                        [((str(r["year"]),), {"sales": n(r["sales"]), "orders": n(r["orders"]), "buyers": n(r["buyers"]), "new_buyers": n(r["new_buyers"])}) for r in snap["model_totals_year"]]),
}
ok = True
for name, (rows, conv, srows) in tables.items():
    live = dict(conv(g) for g in rows); sn = dict(srows)
    bad = [k for k in sorted(set(live) | set(sn), key=str) if live.get(k) != sn.get(k)]
    print(f"{name}: rows live {len(live)} snapshot {len(sn)}, mismatched {len(bad)}, {'PASS' if not bad else 'FAIL'}")
    for k in bad[:3]: print("  ", k, "live", live.get(k), "snap", sn.get(k))
    ok = ok and not bad
print("ALL PARITY PASS" if ok else "PARITY FAIL")
sys.exit(0 if ok else 1)
