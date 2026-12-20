"""Check the new growth measures against the saved report contracts, read-only.

Needs: deployed measures, Azure CLI login, Python 3 and the script 02 helpers.
Run: python scripts/06_report/32_check_new_measures_readonly.py
Expected: one PASS or FAIL per measure, observed extra states, and a final PASS
only when all default-state comparisons pass; exits nonzero on failure.
"""
import importlib.util
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CONTRACT = ROOT / "docs/report-build/contract"
spec = importlib.util.spec_from_file_location("s02", Path(__file__).with_name("02_check_mockup_numbers_readonly.py"))
s02 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s02)


def read(name):
    return json.loads((CONTRACT / name).read_text(encoding="utf-8"))


def query(name, filters, token):
    dax = 'EVALUATE ROW ( "value", CALCULATE ( [' + name + ']' + filters + ' ) )'
    rows = s02.run(dax, token)
    if len(rows) != 1:
        raise ValueError("Expected one row, got " + str(len(rows)))
    return s02.val(rows[0], "value")


def main():
    expected = read("expected_values.json")["states"]["default"]["visuals"]
    live = read("live_values.json")["cards 2013 and 2012 values"][0]
    extra = read("page2_extra_values.json")
    sales_change = live["[s]"] - live["[sp]"]
    checks = {
        "Buyers YoY %": (live["[b]"] / live["[bp]"] - 1, 1e-8),
        "Sales per Order YoY %": (live["[p]"] / live["[pp]"] - 1, 1e-8),
        "Sales Change": (sales_change, 0.01),
        "Top Country": (expected["growth-country-card"]["country"], None),
        "Top Country Share of Growth": (expected["growth-country-card"]["share_percent"] / 100, 1e-8),
        "Top Category": (expected["growth-category"]["category"], None),
        "Top Category Share of Growth": (expected["growth-category"]["share_percent"] / 100, 1e-8),
        "Products Compared": (extra["products_compared"], 0),
        "Products Declined": (extra["products_declined"], 0),
        "Top Decliner": (extra["top_decliners"][0]["product"], None),
        "Summary Subtitle": ("Sales are up 179.8% on 2012 across all countries. Sales per order fell 57.0%.", None),
        "Growth Subtitle": ("United States added $3.81M; Bikes added $9.51M. Road-250 Red- 48 declined most.", None),
    }
    token = s02.token()
    failures = 0
    for name, (want, tolerance) in checks.items():
        try:
            got = query(name, ", 'Date'[Year] = 2013", token)
            passed = got == want if tolerance is None else isinstance(got, (int, float)) and not isinstance(got, bool) and math.isclose(got, want, rel_tol=0, abs_tol=tolerance)
            print(f"{'PASS' if passed else 'FAIL'}: {name}: got {got!r}; expected {want!r}")
            failures += not passed
        except Exception as exc:
            failures += 1
            print(f"FAIL: {name}: {exc}")
    for label, filters in (
        ("Year 2012", ", 'Date'[Year] = 2012"),
        ("United States, 2013", ", 'Date'[Year] = 2013, Customer[Country] = \"United States\""),
        ("No year filter", ""),
    ):
        for name in checks:
            try:
                print(f"OBSERVED: {label}: {name}: {query(name, filters, token)!r}")
            except Exception as exc:
                print(f"OBSERVED: {label}: {name}: query error: {exc}")
    if not failures:
        print("PASS: new measures")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
