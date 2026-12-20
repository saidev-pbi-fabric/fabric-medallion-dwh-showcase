"""
01_app_data_checks_readonly.py
What:     Runs DAX checks on sm_dwh_sales for the Fabric app spec (target sign-off
          screen and findings panel). Read only: it only runs queries.
Needs:    Azure CLI signed in; Python 3 standard library.
Run:      python scripts/09_app/01_app_data_checks_readonly.py
Expected: one block per check with its rows, saved to
          docs/notes/fabric-app-data-checks.json as well.
"""
import json
import pathlib
import subprocess
import sys
import urllib.request

WS = __import__("os").environ["FABRIC_WORKSPACE_ID"]  # set the workspace id in your shell, never in the repo
SM = "<MODEL_ID>"
URL = f"https://api.powerbi.com/v1.0/myorg/groups/{WS}/datasets/{SM}/executeQueries"
OUT = pathlib.Path("docs/notes/fabric-app-data-checks.json")

CHECKS = {
    "by_year": "EVALUATE SUMMARIZECOLUMNS('Date'[Year], \"Sales\", [Sales], \"Orders\", [Orders], \"Buyers\", [Buyers], \"NewBuyers\", [New Buyers])",
    "country_category_2012_2013": "EVALUATE SUMMARIZECOLUMNS(Customer[Country], Product[Category], \"S2012\", [Sales 2012], \"S2013\", [Sales 2013])",
    "top_decliners_2013": "EVALUATE TOPN(5, FILTER(ADDCOLUMNS(VALUES(Product[Product Name]), \"Chg\", CALCULATE([Sales Change], 'Date'[Year] = 2013)), NOT ISBLANK([Chg])), [Chg], ASC)",
    "top_gainers_2013": "EVALUATE TOPN(5, FILTER(ADDCOLUMNS(VALUES(Product[Product Name]), \"Chg\", CALCULATE([Sales Change], 'Date'[Year] = 2013)), NOT ISBLANK([Chg])), [Chg], DESC)",
    "months_2014": "EVALUATE SUMMARIZECOLUMNS('Date'[Month Start], FILTER(ALL('Date'[Year]), 'Date'[Year] >= 2013), \"Sales\", [Sales])",
}


def token() -> str:
    az = "az.cmd" if sys.platform == "win32" else "az"
    out = subprocess.run([az, "account", "get-access-token", "--resource",
                          "https://analysis.windows.net/powerbi/api", "--query", "accessToken", "-o", "tsv"],
                         capture_output=True, text=True, check=True)
    return out.stdout.strip()


def run(dax: str, tok: str) -> list:
    body = json.dumps({"queries": [{"query": dax}], "serializerSettings": {"includeNulls": True}}).encode()
    req = urllib.request.Request(URL, data=body, method="POST",
                                 headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp:
        return json.load(resp)["results"][0]["tables"][0].get("rows", [])


def main() -> None:
    tok = token()
    result = {}
    for name, dax in CHECKS.items():
        rows = run(dax, tok)
        result[name] = rows
        print(f"== {name} ({len(rows)} rows)")
        for r in rows[:40]:
            print("  ", {k.split("[")[-1].rstrip("]"): v for k, v in r.items()})
    OUT.write_text(json.dumps(result, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
