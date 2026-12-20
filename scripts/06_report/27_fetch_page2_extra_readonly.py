"""
27_fetch_page2_extra_readonly.py
What:     Fetches the page 2 numbers that live_values.json does not hold: sales per product
          for 2012 and 2013, the change, the top gainers, the top decliners, and the count of
          products that declined. Writes docs/report-build/contract/page2_extra_values.json.
          Read only: it runs one DAX query against the live semantic model.
Needs:    Azure CLI signed in; Python 3 standard library; script 02 in the same folder (reused
          for the token and the query call).
Run:      python scripts/06_report/27_fetch_page2_extra_readonly.py
Expected: one summary line (products compared, declined, top gainer, top decliner) and the
          output file path.
"""
import importlib.util
import json
import pathlib

here = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("s02", here / "02_check_mockup_numbers_readonly.py")
s02 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s02)

DAX = """
EVALUATE
ADDCOLUMNS (
    VALUES ( Product[Product Name] ),
    "s2012", CALCULATE ( [Sales], 'Date'[Year] = 2012 ),
    "s2013", CALCULATE ( [Sales], 'Date'[Year] = 2013 )
)
"""

tok = s02.token()
rows = s02.run(DAX, tok)
items = []
for r in rows:
    name = r.get("Product[Product Name]")
    a = r.get("[s2012]") or 0
    b = r.get("[s2013]") or 0
    items.append({"product": name, "sales_2012": a, "sales_2013": b, "change": b - a})

both = [i for i in items if i["sales_2012"] and i["sales_2013"] is not None]
both.sort(key=lambda i: i["change"], reverse=True)
declined = [i for i in both if i["change"] < 0]
out = {
    "source": "live DAX query on sm_dwh_sales, Sales measure, Date[Year] 2012 and 2013",
    "products_compared": len(both),
    "products_declined": len(declined),
    "top_gainers": both[:3],
    "top_decliners": sorted(declined, key=lambda i: i["change"])[:3],
}
path = pathlib.Path("docs/report-build/contract/page2_extra_values.json")
path.write_text(json.dumps(out, indent=2), encoding="utf-8")
print("compared %d, declined %d, top gainer %s, top decliner %s" % (
    out["products_compared"], out["products_declined"],
    out["top_gainers"][0]["product"] if out["top_gainers"] else "none",
    out["top_decliners"][0]["product"] if out["top_decliners"] else "none"))
print("wrote", path)
