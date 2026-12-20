"""
02_check_mockup_numbers_readonly.py
What:     Phase A check. Runs DAX against the live semantic model sm_dwh_sales
          for every number the mock-up shows, formats it the way the mock-up
          would, and looks for that text on the right mock-up page. Also counts
          placeholder cells ("from model") and writes every live value to
          docs/report-build/contract/live_values.json for the page specs.
          Read only: it only runs queries.
Needs:    01_extract_mockup_readonly.py run first; Azure CLI signed in (token
          for the Power BI API); Python 3 standard library.
Run:      python scripts/06_report/02_check_mockup_numbers_readonly.py
Expected: one PASS, MISS or ERROR line per check, then a summary. Exit code 1
          if any check is MISS or ERROR. MISS means the live value is not on
          the mock-up page: a mismatch, or the mock-up writes it another way
          (read the line before changing the mock-up).
"""
import json
import pathlib
import re
import subprocess
import sys
import urllib.error
import urllib.request

WS = "<WORKSPACE_ID>"
SM = "<MODEL_ID>"
URL = f"https://api.powerbi.com/v1.0/myorg/groups/{WS}/datasets/{SM}/executeQueries"
EXTRACT = pathlib.Path("docs/report-build/contract/mockup_extract.json")
LIVE_OUT = pathlib.Path("docs/report-build/contract/live_values.json")


def token() -> str:
    az = "az.cmd" if sys.platform == "win32" else "az"
    out = subprocess.run(
        [az, "account", "get-access-token", "--resource",
         "https://analysis.windows.net/powerbi/api", "--query", "accessToken", "-o", "tsv"],
        capture_output=True, text=True, check=True)
    return out.stdout.strip()


def run(dax: str, tok: str) -> list:
    body = json.dumps({"queries": [{"query": dax}], "serializerSettings": {"includeNulls": True}}).encode()
    req = urllib.request.Request(URL, data=body, method="POST", headers={
        "Authorization": f"Bearer {tok}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as resp:
            data = json.load(resp)
    except urllib.error.HTTPError as exc:
        raise RuntimeError(exc.read().decode("utf-8", "replace")[:300]) from None
    res = data["results"][0]
    if "error" in res:
        raise RuntimeError(res["error"])
    t = res["tables"][0]
    if "error" in t:
        raise RuntimeError(t["error"])
    return t.get("rows", [])


MOCKUP = pathlib.Path("docs/mockups/sales_review_mockup.html")


def norm(s: str) -> str:
    return " ".join(s.split()).replace("−", "-").replace("–", "-")


def on_page(want: str, page_txt: str) -> bool:
    """Whole-token match: 294 must not match inside 13,294, and 3.6% not inside 13.6%."""
    pat = r"(?<![\d,.])" + re.escape(norm(want)) + r"(?![\d])"
    return re.search(pat, page_txt) is not None


def page_text(page: dict) -> str:
    parts = []
    for v in page["visuals"]:
        parts.extend(v["text"])
    for row in page["spec"]:
        parts.extend(row)
    return norm(" ".join(parts))


def n0(x):
    return f"{x:,.0f}"


def pct1(x):
    return f"{x * 100:.1f}%"


def spct1(x):
    return f"{x * 100:+.1f}%"


def val(row, key):
    for k, v in row.items():
        if k.endswith("[" + key + "]") or k == key or k == "[" + key + "]":
            return v
    raise KeyError(key)


def main():
    if EXTRACT.stat().st_mtime < MOCKUP.stat().st_mtime:
        sys.exit("STOP: the extract is older than the mock-up. Run 01_extract_mockup_readonly.py again.")
    pages = json.loads(EXTRACT.read_text(encoding="utf-8"))
    text = {i + 1: page_text(p) for i, p in enumerate(pages)}
    tok = token()
    live = {}
    fails = 0

    def check(page, name, dax, build):
        """build(rows) returns a list of expected strings."""
        nonlocal fails
        try:
            rows = run(dax, tok)
            live[name] = rows
            want = build(rows)
            if not want:
                raise RuntimeError("empty expected list: the live query returned no rows")
            missing = [w for w in want if not on_page(w, text[page])]
            if missing:
                fails += 1
                print(f"MISS  p{page} {name}: {len(missing)} of {len(want)} not on page: {missing[:6]}")
            else:
                print(f"PASS  p{page} {name}: {len(want)} values on the page")
        except Exception as exc:  # noqa: BLE001
            fails += 1
            print(f"ERROR p{page} {name}: {str(exc)[:200]}")


    def in_order(page, items):
        """Expected strings, plus a failure marker if the items do not appear in this order."""
        pos = [text[page].find(norm(i)) for i in items]
        if any(p < 0 for p in pos):
            return list(items)
        return list(items) if pos == sorted(pos) else list(items) + ["ORDER DIFFERS: " + ", ".join(items[:3]) + "..."]

    Y = "'Date'[Year]"
    # ---------- Page 1 ----------
    check(1, "monthly sales and orders 2011-2013",
          f'EVALUATE CALCULATETABLE(SUMMARIZECOLUMNS(\'Date\'[Year], \'Date\'[Month Name], "s", [Sales], "o", [Orders]), {Y} >= 2011, {Y} <= 2013)',
          lambda r: [n0(val(x, "s")) for x in r] + [n0(val(x, "o")) for x in r])
    check(1, "sales by year (matrix totals)",
          f'EVALUATE CALCULATETABLE(SUMMARIZECOLUMNS({Y}, "s", [Sales]), {Y} >= 2011, {Y} <= 2013)',
          lambda r: [n0(val(x, "s")) for x in r])
    check(1, "cards 2013 and 2012 values",
          f'EVALUATE ROW("s", CALCULATE([Sales], {Y}=2013), "sp", CALCULATE([Sales Prior Year], {Y}=2013), '
          f'"o", CALCULATE([Orders], {Y}=2013), "op", CALCULATE([Orders Prior Year], {Y}=2013), '
          f'"b", CALCULATE([Buyers], {Y}=2013), "bp", CALCULATE([Buyers Prior Year], {Y}=2013), '
          f'"p", CALCULATE([Sales per Order], {Y}=2013), "pp", CALCULATE([Sales per Order Prior Year], {Y}=2013))',
          lambda r: (lambda x: [n0(x["[s]"]), n0(x["[o]"]), n0(x["[b]"]), n0(x["[p]"]),
                                spct1(x["[s]"] / x["[sp]"] - 1), spct1(x["[o]"] / x["[op]"] - 1),
                                spct1(x["[b]"] / x["[bp]"] - 1), spct1(x["[p]"] / x["[pp]"] - 1),
                                n0(x["[bp]"]), n0(x["[pp]"])])(r[0]))
    check(1, "basket orders by year",
          f'EVALUATE CALCULATETABLE(SUMMARIZECOLUMNS({Y}, \'Basket Type\'[Basket Type], "v", [Basket Orders]), {Y} >= 2011, {Y} <= 2013)',
          lambda r: [n0(val(x, "v")) for x in r])
    # ---------- Page 2 ----------
    check(2, "sales by country 2012 and 2013, change",
          f'EVALUATE SUMMARIZECOLUMNS(Customer[Country], "a", CALCULATE([Sales], {Y}=2012), "b", CALCULATE([Sales], {Y}=2013))',
          lambda r: [f"{(val(x, 'b') or 0) - (val(x, 'a') or 0):+,.0f}" for x in r]
          + [n0(sum((val(x, "a") or 0) for x in r)), n0(sum((val(x, "b") or 0) for x in r))])
    check(2, "sales by category 2012 and 2013, change",
          f'EVALUATE SUMMARIZECOLUMNS(Product[Category], "a", CALCULATE([Sales], {Y}=2012), "b", CALCULATE([Sales], {Y}=2013))',
          lambda r: [f"{(val(x, 'b') or 0) - (val(x, 'a') or 0):+,.0f}" for x in r if val(x, "Category") != "n/a"])
    check(2, "bubble 2013: buyers, sales per buyer, sales by country",
          f'EVALUATE SUMMARIZECOLUMNS(Customer[Country], "b", CALCULATE([Buyers], {Y}=2013), "p", CALCULATE([Sales per Buyer], {Y}=2013), "s", CALCULATE([Sales], {Y}=2013))',
          lambda r: [n0(val(x, "b")) for x in r if val(x, "Country") != "n/a"]
          + [n0(val(x, "p")) for x in r if val(x, "Country") != "n/a"]
          + [n0(val(x, "s")) for x in r if val(x, "Country") != "n/a"])
    check(2, "top 10 products by sales, every row in order",
          'EVALUATE TOPN(10, SUMMARIZECOLUMNS(Product[Product Name], Product[Category], "s", [Sales], "sh", [Sales Share]), [s], DESC) ORDER BY [s] DESC, Product[Product Name] ASC',
          lambda r: in_order(2, [val(x, "Product Name") for x in r]) + [n0(val(x, "s")) for x in r] + [pct1(val(x, "sh")) for x in r])
    check(2, "US vs Australia 2013 (text box)",
          f'EVALUATE ROW("us", CALCULATE([Sales], {Y}=2013, Customer[Country]="United States"), "au", CALCULATE([Sales], {Y}=2013, Customer[Country]="Australia"))',
          lambda r: [f"{r[0]['[us]'] / 1e6:.2f}M", f"{r[0]['[au]'] / 1e6:.2f}M"])
    # ---------- Page 3 ----------
    check(3, "customer cards (all dates)",
          'EVALUATE ROW("r", [Repeat Buyers], "rs", [Repeat Buyer Sales %], "t", [Top 20% Buyers Sales %], "a", [Add-on Return Rate], "ab", [Add-on Buyers], "ar", [Add-on Buyers Returned])',
          lambda r: (lambda x: [n0(x["[r]"]), pct1(x["[rs]"]), pct1(x["[t]"]), pct1(x["[a]"]), n0(x["[ab]"]), n0(x["[ar]"])])(r[0]))
    check(3, "new buyers by first order year",
          f'EVALUATE SUMMARIZECOLUMNS({Y}, "v", [New Buyers])',
          lambda r: [n0(val(x, "v")) for x in r if val(x, "Year") is not None])
    check(3, "age band sales and buyers",
          'EVALUATE SUMMARIZECOLUMNS(\'Age Band\'[Age Band], "s", [Age Band Sales], "b", [Age Band Buyers])',
          lambda r: [n0(val(x, "s")) for x in r] + [n0(val(x, "b")) for x in r])
    check(3, "Pareto 20 percent point",
          'EVALUATE ROW("v", CALCULATE([Cumulative Sales Share by Buyer Rank], \'Buyer Rank\'[Buyer Rank Percent] = 20))',
          lambda r: [pct1(r[0]["[v]"])])
    check(3, "customers by sales, top 8, every row in order (tie: Customer Number ascending)",
          'EVALUATE TOPN(8, SUMMARIZECOLUMNS(Customer[Customer Number], "s", [Sales], "o", [Orders]), [s], DESC, Customer[Customer Number], ASC) ORDER BY [s] DESC, Customer[Customer Number] ASC',
          lambda r: in_order(3, [val(x, "Customer Number") for x in r]) + [n0(val(x, "s")) for x in r])
    # ---------- Page 4 ----------
    cust = 'Customer[Customer Number] = "AW00012132"'
    check(4, "customer AW00012132 header",
          f'EVALUATE ROW("c", CALCULATE(SELECTEDVALUE(Customer[Country]), {cust}), "o", CALCULATE([Orders], {cust}), '
          f'"s", CALCULATE([Sales], {cust}), "f", FORMAT(CALCULATE(MINX(FILTER(VALUES(\'Date\'[Date]), [Sales Lines] > 0), \'Date\'[Date]), {cust}), "yyyy-mm-dd"), '
          f'"l", FORMAT(CALCULATE(MAXX(FILTER(VALUES(\'Date\'[Date]), [Sales Lines] > 0), \'Date\'[Date]), {cust}), "yyyy-mm-dd"))',
          lambda r: [r[0]["[c]"], n0(r[0]["[o]"]), n0(r[0]["[s]"]), r[0]["[f]"], r[0]["[l]"], "AW00012132"])
    check(4, "customer AW00012132 orders, every row",
          'EVALUATE FILTER(SUMMARIZECOLUMNS(Sales[Order Number], FILTER(ALL(Customer[Customer Number]), Customer[Customer Number] = "AW00012132"), "d", FORMAT(MIN(Sales[order_date]), "yyyy-mm-dd"), "l", [Sales Lines], "s", [Sales]), NOT ISBLANK([s])) ORDER BY [d] ASC, Sales[Order Number] ASC',
          lambda r: (lambda rr: in_order(4, [val(x, "Order Number") for x in rr]) + [val(x, "d") for x in rr]
                     + [n0(val(x, "l")) for x in rr] + [n0(val(x, "s")) for x in rr] + [n0(sum(val(x, "l") for x in rr))])(
              [x for x in r if val(x, "s") is not None and val(x, "Order Number")]))
    text[4] += " VISIBLE STILL"  # lets the word check below match the marker only
    check(4, "Sales[Order Number] is visible in the model",
          'EVALUATE SELECTCOLUMNS(FILTER(INFO.VIEW.COLUMNS(), [Table] = "Sales" && [Name] = "Order Number"), "hidden", [IsHidden])',
          lambda r: ["VISIBLE" if r and r[0].get("[hidden]") in (False, 0, "false") else "STILL HIDDEN"])
    # ---------- shapes drawn from live values (script 05) ----------
    raw = MOCKUP.read_text(encoding="utf-8")
    plotted = ["United States", "Australia", "United Kingdom", "Germany", "France", "Canada"]
    pcts = [1] + list(range(5, 101, 5))
    pareto_html = raw[raw.index("Sales Share by Buyer Rank (Pareto)"):]
    pareto_d = re.search(r'<path d="(M46[^"]*)" fill="none" stroke="#4c6ee6"', pareto_html).group(1)
    verts = re.findall(r"(-?[\d.]+),(-?[\d.]+)", pareto_d)

    def curve_ok(r):
        ranks = sorted(r, key=lambda x: int(val(x, "Buyer Rank Percent")))
        exp = [("46.0", "200.0")] + [(f"{46.0 + (372.0 - 46.0) * int(val(x, 'Buyer Rank Percent')) / 100.0:.1f}",
                                       f"{200.0 - (200.0 - 14.0) * val(x, 'v'):.1f}") for x in ranks]
        return ["ON CURVE"] if len(r) == 21 and exp == verts else [f"CURVE DIFFERS ({len(r)} live ranks, {len(verts)} vertices drawn)"]

    text[3] += " ON CURVE"  # marker word: a curve that differs produces another string and fails
    check(3, "Pareto curve: all 21 ranks, vertices in order",
          "EVALUATE SUMMARIZECOLUMNS('Buyer Rank'[Buyer Rank Percent], FILTER(VALUES('Buyer Rank'[Buyer Rank Percent]), 'Buyer Rank'[Buyer Rank Percent] IN {"
          + ",".join(str(p) for p in pcts) + '}), "v", [Cumulative Sales Share by Buyer Rank])',
          curve_ok)

    bub_html = raw[raw.index("Markets 2013: Buyers"):]
    dashed = re.findall(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)" stroke="#75758a" stroke-width="1.3" stroke-dasharray="5 3"/>', bub_html)[:2]

    def bubble_ok(r):
        rr = [x for x in r if val(x, "Country") in plotted]
        if len(rr) != 6 or any(val(x, "b") is None or val(x, "p") is None for x in rr):
            return ["NEED SIX COUNTRIES WITH VALUES"]
        ab = round(sum(val(x, "b") for x in rr) / 6)
        ap = round(sum(val(x, "p") for x in rr) / 6)
        xb = 64.0 + (614.0 - 64.0) * ab / 8000.0
        yp = 290.0 - (290.0 - 14.0) * (ap - 600) / (1400 - 600)
        lines_ok = len(dashed) == 2 and abs(float(dashed[0][0]) - xb) < 0.06 and abs(float(dashed[1][1]) - yp) < 0.06
        return [f"Average Buyers: {ab:,}", f"Average Sales per Buyer: {ap:,}"] + (["LINES OK"] if lines_ok else [f"LINES DIFFER (want x {xb:.1f}, y {yp:.1f})"])

    text[2] += " LINES OK"
    check(2, "bubble average lines (position) and labels, six plotted countries",
          f'EVALUATE SUMMARIZECOLUMNS(Customer[Country], "b", CALCULATE([Buyers], {Y}=2013), "p", CALCULATE([Sales per Buyer], {Y}=2013))',
          bubble_ok)
    # Known findings, printed so they reach the report (see the plan, Phase A).
    print("NOTE  p3 customers table: AW00012301 and AW00012132 tie at 13,294 sales. Tie order accepted (decision 4, 2026-12-11): the Power BI test compares tied customers as a group.")

    # ---------- placeholders ----------
    print("--- placeholder cells ('from model') per page ---")
    for i, p in enumerate(pages, 1):
        n = sum(c.count("from model") for row in p["spec"] for c in row)
        print(f"p{i}: {n} placeholder cells")

    if not fails:  # keep the last good snapshot when any query failed
        LIVE_OUT.write_text(json.dumps(live, indent=1, ensure_ascii=False, default=str), encoding="utf-8")
    print(f"--- {'ALL CHECKS PASSED' if not fails else str(fails) + ' CHECK(S) NOT PASSED'}; live values in {LIVE_OUT} ---")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
