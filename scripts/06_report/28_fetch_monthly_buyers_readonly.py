"""
28_fetch_monthly_buyers_readonly.py
What:     Fetches Buyers per month (2011 to 2013), the one sparkline series that live_values.json
          does not hold. Writes docs/report-build/contract/monthly_buyers_values.json.
          Read only: one DAX query against the live semantic model.
Needs:    Azure CLI signed in; Python 3 standard library; script 02 in the same folder.
Run:      python scripts/06_report/28_fetch_monthly_buyers_readonly.py
Expected: one line with the number of month rows and the output path.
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
SUMMARIZECOLUMNS ( 'Date'[Year], 'Date'[Month Number], "buyers", [Buyers] )
ORDER BY 'Date'[Year], 'Date'[Month Number]
"""
rows = s02.run(DAX, s02.token())
out = [{"year": r["Date[Year]"], "month": r["Date[Month Number]"], "buyers": r["[buyers]"]} for r in rows]
path = pathlib.Path("docs/report-build/contract/monthly_buyers_values.json")
path.write_text(json.dumps(out, indent=2), encoding="utf-8")
print("rows", len(out), "->", path)
