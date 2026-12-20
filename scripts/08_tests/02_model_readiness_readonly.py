# What: Step 8 readiness part 2, read only. Runs one DAX query on sm_dwh_sales for the 7 matrix measures in
#       filter state A (2013, all countries) to prove model query access works, and prints the values.
# Prereq: az login done. Nothing is written or refreshed. Same REST route as scripts/06_report/02_check_mockup_numbers_readonly.py.
# Run:    py scripts/08_tests/02_model_readiness_readonly.py
# Output: one line per measure (name and value), or the error text if a measure name or the access fails.
import json
import subprocess
import urllib.error
import urllib.request

WS = __import__("os").environ["FABRIC_WORKSPACE_ID"]  # set the workspace id in your shell, never in the repo
SM = "<MODEL_ID>"   # semantic model sm_dwh_sales
URL = f"https://api.powerbi.com/v1.0/myorg/groups/{WS}/datasets/{SM}/executeQueries"

# Measure names from the Step 8 plan matrix. The year filter uses the date table's calendar year column;
# if the column name differs, the error text below says so and we read the model definition next.
MEASURES = ["Sales", "Orders", "Buyers", "Sales per Order", "Sales YoY %", "Orders YoY %", "Buyers YoY %"]


def token() -> str:
    out = subprocess.run(
        ["az.cmd", "account", "get-access-token", "--resource", "https://analysis.windows.net/powerbi/api",
         "--query", "accessToken", "-o", "tsv"], capture_output=True, text=True, check=True)
    return out.stdout.strip()


def run(dax: str, tok: str):
    body = json.dumps({"queries": [{"query": dax}], "serializerSettings": {"includeNulls": True}}).encode()
    req = urllib.request.Request(URL, data=body, method="POST", headers={
        "Authorization": f"Bearer {tok}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as exc:
        return "HTTP ERROR: " + exc.read().decode("utf-8", "replace")[:300]
    res = data["results"][0]
    if "error" in res:
        return "ERROR: " + json.dumps(res["error"])[:300]
    t = res["tables"][0]
    return t.get("rows", [])


tok = token()
# First prove access with a query that needs no filter.
print("ACCESS:", run('EVALUATE ROW("rows", COUNTROWS(Sales))', tok))
# Then the 7 measures with no year filter (the filter states are applied in the real check).
cols = ", ".join(f'"{m}", [{m}]' for m in MEASURES)
print("MEASURES (no filter):", run(f"EVALUATE ROW({cols})", tok))
