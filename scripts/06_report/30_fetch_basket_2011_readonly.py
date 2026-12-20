"""
30_fetch_basket_2011_readonly.py
What:     Fetches Orders per basket type for 2011 to 2013 (the rows missing in live_values.json).
          Writes docs/report-build/contract/basket_values.json. Read only: one DAX query.
Needs:    Azure CLI signed in; script 02 in the same folder.
Run:      python scripts/06_report/30_fetch_basket_2011_readonly.py
Expected: one line with the row count.
"""
import importlib.util, json, pathlib
here = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("s02", here / "02_check_mockup_numbers_readonly.py")
s02 = importlib.util.module_from_spec(spec); spec.loader.exec_module(s02)
rows = s02.run("EVALUATE SUMMARIZECOLUMNS('Date'[Year], 'Basket Type'[Basket Type], \"o\", [Basket Orders]) ORDER BY 'Date'[Year]", s02.token())
p = pathlib.Path("docs/report-build/contract/basket_values.json")
p.write_text(json.dumps(rows, indent=2), encoding="utf-8")
print("rows", len(rows), "->", p)
for r in rows: print(r)
