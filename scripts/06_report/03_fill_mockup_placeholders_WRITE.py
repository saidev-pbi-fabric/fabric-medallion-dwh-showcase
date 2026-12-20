"""
03_fill_mockup_placeholders_WRITE.py
What:     Replaces the "from model" placeholder cells in docs/mockups/sales_review_mockup.html
          with live values from the semantic model sm_dwh_sales:
            page 2: Top 10 products table (rows 2 to 10; names, category, sales, share, bar width)
            page 3: Customers by Sales table (top 8; sort = Sales descending, then Customer Number
                    ascending, so the tie at 13,294 is fixed)
            page 4: Orders table of customer AW00012132, its total row, and the Sales by Order
                    column chart (real bar heights and order numbers)
          WRITE: it edits the mock-up file in place (git tracks it). It only reads the model.
Needs:    Azure CLI signed in (token for the Power BI API); Python 3 standard library.
Run:      python scripts/06_report/03_fill_mockup_placeholders_WRITE.py
Expected: prints the number of placeholders before and after in the three tables. Safe to run
          twice: rows are rebuilt from live values each time.
"""
import pathlib
import re
import subprocess
import sys
import json
import urllib.error
import urllib.request

WS = "<WORKSPACE_ID>"
SM = "<MODEL_ID>"
URL = f"https://api.powerbi.com/v1.0/myorg/groups/{WS}/datasets/{SM}/executeQueries"
HTML = pathlib.Path("docs/mockups/sales_review_mockup.html")


def token() -> str:
    az = "az.cmd" if sys.platform == "win32" else "az"
    out = subprocess.run([az, "account", "get-access-token", "--resource",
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
        raise RuntimeError(exc.read().decode("utf-8", "replace")[:400]) from None
    res = data["results"][0]
    if "error" in res or "error" in res["tables"][0]:
        raise RuntimeError(str(res)[:400])
    return res["tables"][0]["rows"]


def col(row, name):
    for k, v in row.items():
        if k.endswith("[" + name + "]") or k == name:
            return v
    raise KeyError(name)


def n0(x):
    return f"{x:,.0f}"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def replace_table(html, header_text, new_tbody):
    """Swap the <tbody> of the table whose header contains header_text."""
    start = html.index(header_text)
    t0 = html.rfind("<table", 0, start)
    b0 = html.index("<tbody>", t0)
    b1 = html.index("</tbody>", b0) + len("</tbody>")
    return html[:b0] + new_tbody + html[b1:]


def main():
    html = HTML.read_text(encoding="utf-8")
    before = html.count("from model")
    tok = token()

    # ---- page 2: top 10 products ----
    top = run('EVALUATE TOPN(10, SUMMARIZECOLUMNS(Product[Product Name], Product[Category], "s", [Sales], "sh", [Sales Share]), [s], DESC) '
              'ORDER BY [s] DESC, Product[Product Name] ASC', tok)
    mx = col(top[0], "s")
    rows = []
    for i, r in enumerate(top, 1):
        w = round(col(r, "s") / mx * 100)
        rows.append(
            f'<tr><td>{i}</td><td>{esc(col(r, "Product Name"))}</td><td>{esc(col(r, "Category"))}</td>'
            f'<td class="r"><div class="dbarwrap"><div class="bk"><i style="width:{w}%"></i></div>'
            f'<span>{n0(col(r, "s"))}</span></div></td><td class="r">{col(r, "sh") * 100:.1f}%</td></tr>')
    html = replace_table(html, "<th>Product Name</th>", "<tbody>" + "".join(rows) + "</tbody>")

    # ---- page 3: customers by sales, top 8 with tie break ----
    cus = run('EVALUATE TOPN(8, SUMMARIZECOLUMNS(Customer[Customer Number], "s", [Sales], "o", [Orders]), [s], DESC, Customer[Customer Number], ASC) '
              'ORDER BY [s] DESC, Customer[Customer Number] ASC', tok)
    rows = [f'<tr><td>{esc(col(r, "Customer Number"))}</td><td class="r">{n0(col(r, "s"))}</td><td class="r">{n0(col(r, "o"))}</td></tr>'
            for r in cus]
    html = replace_table(html, "<th>Customer Number</th>", "<tbody>" + "".join(rows) + "</tbody>")

    # ---- page 4: orders of AW00012132 ----
    c = 'Customer[Customer Number] = "AW00012132"'
    od = run('EVALUATE FILTER(SUMMARIZECOLUMNS(Sales[Order Number], FILTER(ALL(Customer[Customer Number]), Customer[Customer Number] = "AW00012132"), "d", FORMAT(MIN(Sales[order_date]), "yyyy-mm-dd"), '
             '"l", [Sales Lines], "s", [Sales]), NOT ISBLANK([s])) ORDER BY [d] ASC, Sales[Order Number] ASC', tok)
    od = [r for r in od if col(r, "s") is not None and col(r, "Order Number")]
    rows = [f'<tr><td>{esc(col(r, "Order Number"))}</td><td>{col(r, "d")}</td><td class="r">{n0(col(r, "l"))}</td><td class="r">{n0(col(r, "s"))}</td></tr>'
            for r in od]
    tot_l = sum(col(r, "l") for r in od)
    tot_s = sum(col(r, "s") for r in od)
    rows.append(f'<tr class="tot"><td>Total</td><td></td><td class="r">{n0(tot_l)}</td><td class="r">{n0(tot_s)}</td></tr>')
    html = replace_table(html, "<th>Order Number</th>", "<tbody>" + "".join(rows) + "</tbody>")

    # ---- page 4: Sales by Order chart ----
    k = html.index("Sales by Order (column chart)")
    s0 = html.index("<svg", k)
    s1 = html.index("</svg>", s0) + len("</svg>")
    parts = ['<svg width="438" height="222" viewBox="0 0 438 222">',
             '<line x1="40.0" y1="180.0" x2="426.0" y2="180.0" stroke="#75758a" stroke-width="1"/>',
             '<line x1="40.0" y1="56.0" x2="426.0" y2="56.0" stroke="#d9d9dd" stroke-width="1"/>']
    mxs = max(col(r, "s") for r in od)
    x = 54.6
    for r in od:
        h = round(col(r, "s") / mxs * 124, 1)
        parts.append(f'<rect x="{x}" y="{180 - h}" width="48.0" height="{h}" fill="#4c6ee6"/>')
        parts.append(f'<text x="{x + 24}" y="196.0" font-size="10" text-anchor="middle" fill="#75758a" font-weight="400" >{esc(col(r, "Order Number"))}</text>')
        parts.append(f'<text x="{x + 24}" y="{180 - h - 4}" font-size="10" text-anchor="middle" fill="#17171c" font-weight="400" >{n0(col(r, "s"))}</text>')
        x += 77.2
    parts.append('</svg>')
    html = html[:s0] + "".join(parts) + html[s1:]

    HTML.write_text(html, encoding="utf-8")
    print(f"placeholders before: {before}, after: {html.count('from model')}")
    print(f"top10 rows {len(top)}, customer rows {len(cus)}, order rows {len(od)}, order total {n0(tot_s)} sales, {n0(tot_l)} lines")


if __name__ == "__main__":
    main()
