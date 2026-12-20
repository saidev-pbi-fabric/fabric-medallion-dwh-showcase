"""
test_measures_readonly.py
What:     Runs DAX queries against the live semantic model sm_dwh_sales and
          compares each measure with the reference numbers read from the
          warehouse with SQL (docs/semantic/business_problem.md section 6 and
          docs/semantic/model_design.md section 5). Read only.
Needs:    Azure CLI signed in (token for the Power BI API); Python 3 standard
          library; "Dataset Execute Queries REST API" allowed for the user.
Run:      python tests/06_semantic/test_measures_readonly.py
Expected: one PASS line per check, then "ALL n CHECKS PASSED". Exit code 1 on
          any FAIL.
"""
import json
import subprocess
import sys
import urllib.request

WS = "<WORKSPACE_ID>"
SM = "<MODEL_ID>"
URL = f"https://api.powerbi.com/v1.0/myorg/groups/{WS}/datasets/{SM}/executeQueries"


def token() -> str:
    az = "az.cmd" if sys.platform == "win32" else "az"
    out = subprocess.run(
        [az, "account", "get-access-token", "--resource",
         "https://analysis.windows.net/powerbi/api", "--query", "accessToken", "-o", "tsv"],
        capture_output=True, text=True, check=True)
    return out.stdout.strip()


TODO_FROM_LIVE = "TODO_FROM_LIVE"

# Fill from 04_parity_addon_return_readonly.sql (all dates).
NO_RETURN_CUSTOMER_KEY = 3  # SQL 04, all dates, 2026-12-10


def run(dax: str, access_token: str) -> list:
    body = json.dumps({"queries": [{"query": dax}], "serializerSettings": {"includeNulls": True}}).encode()
    req = urllib.request.Request(URL, data=body, method="POST", headers={
        "Authorization": f"Bearer {access_token}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req) as resp:
        data = json.load(resp)
    if "error" in data:
        raise RuntimeError(data["error"])
    if not data.get("results"):
        raise RuntimeError(f"no results in response: {data!r}")
    result = data["results"][0]
    if "error" in result:
        raise RuntimeError(result["error"])
    tables = result.get("tables")
    if not tables:
        raise RuntimeError(f"no tables in result: {result!r}")
    if "error" in tables[0]:
        raise RuntimeError(tables[0]["error"])
    return tables[0].get("rows", [])


# (name, DAX, group key or None for ROW, expected values, tolerance)
# None as a value means DAX BLANK. An empty group mapping means no rows.
CHECKS = [
    ("Date table bounds, full calendar years",
     """EVALUATE ROW("first", VALUE(FORMAT(MIN('Date'[Date]), "yyyymmdd")),
                     "last", VALUE(FORMAT(MAX('Date'[Date]), "yyyymmdd")),
                     "days", DISTINCTCOUNT('Date'[Date]))""",
     None, {"[first]": 20100101, "[last]": 20141231, "[days]": 1826}, 0),
    ("Totals, all dates",
     'EVALUATE ROW("Sales",[Sales],"Orders",[Orders],"Lines",[Sales Lines],"Buyers",[Buyers],"Products",[Products Sold])',
     None, {"[Sales]": 29356250, "[Orders]": 27659, "[Lines]": 60398, "[Buyers]": 18484, "[Products]": 130}, 0),
    ("Sales by year",
     'EVALUATE SUMMARIZECOLUMNS(\'Date\'[Year], "v", [Sales])',
     "Date[Year]", {None: 4992, 2010: 43419, 2011: 7075088, 2012: 5842231, 2013: 16344878, 2014: 45642}, 0),
    ("Orders by year",
     'EVALUATE SUMMARIZECOLUMNS(\'Date\'[Year], "v", [Orders])',
     "Date[Year]", {None: 15, 2010: 14, 2011: 2216, 2012: 3269, 2013: 21287, 2014: 871}, 0),
    ("Buyers by year",
     'EVALUATE SUMMARIZECOLUMNS(\'Date\'[Year], "v", [Buyers])',
     "Date[Year]", {None: 15, 2010: 14, 2011: 2216, 2012: 3255, 2013: 17427, 2014: 834}, 0),
    ("Sales per Order by year",
     'EVALUATE SUMMARIZECOLUMNS(\'Date\'[Year], "v", [Sales per Order])',
     "Date[Year]", {None: 4992 / 15, 2010: 43419 / 14, 2011: 7075088 / 2216,
                    2012: 5842231 / 3269, 2013: 16344878 / 21287, 2014: 45642 / 871}, 0.01),
    ("Sales by category",
     'EVALUATE SUMMARIZECOLUMNS(Product[Category], "v", [Sales])',
     "Product[Category]", {"Bikes": 28316272, "Accessories": 700262, "Clothing": 339716}, 0),
    ("Sales Share by category",
     'EVALUATE SUMMARIZECOLUMNS(Product[Category], "v", [Sales Share])',
     "Product[Category]", {"Bikes": 0.964574, "Accessories": 0.023854, "Clothing": 0.011572}, 0.000001),
    ("Sales by product line",
     'EVALUATE SUMMARIZECOLUMNS(Product[Product Line], "v", [Sales])',
     "Product[Product Line]", {"Road": 14622850, "Mountain": 10250982, "Touring": 3879135, "Other Sales": 603283}, 0),
    ("Sales by country",
     'EVALUATE SUMMARIZECOLUMNS(Customer[Country], "v", [Sales])',
     "Customer[Country]", {"United States": 9162327, "Australia": 9060172, "United Kingdom": 3391376,
                           "Germany": 2894066, "France": 2643751, "Canada": 1977738, "n/a": 226820}, 0),
    ("Buyers by country",
     'EVALUATE SUMMARIZECOLUMNS(Customer[Country], "v", [Buyers])',
     "Customer[Country]", {"United States": 7482, "Australia": 3591, "United Kingdom": 1913,
                          "Germany": 1780, "France": 1810, "Canada": 1571, "n/a": 337}, 0),
    ("Repeat Buyers, all dates", 'EVALUATE ROW("v", [Repeat Buyers])', None, {"[v]": 6865}, 0),
    ("One-Order Buyers, all dates", 'EVALUATE ROW("v", [One-Order Buyers])', None, {"[v]": 11619}, 0),
    ("Repeat Buyer Sales %, all dates", 'EVALUATE ROW("v", [Repeat Buyer Sales %])', None, {"[v]": (29356250 - 6747035) / 29356250}, 1e-06),
    ("Top 10 Buyers Sales %, all dates", 'EVALUATE ROW("v", [Top 10 Buyers Sales %])', None, {"[v]": 132023 / 29356250}, 1e-06),
    ("Top 20% Buyers Sales %, all dates", 'EVALUATE ROW("v", [Top 20% Buyers Sales %])', None, {"[v]": 19491417 / 29356250}, 1e-06),
    ("New Buyers, all dates", 'EVALUATE ROW("v", [New Buyers])', None, {"[v]": 18482}, 0),
    ("New Buyers by year",
     'EVALUATE SUMMARIZECOLUMNS(\'Date\'[Year], "v", [New Buyers])',
     "Date[Year]", {2010: 14, 2011: 2216, 2012: 3225, 2013: 12521, 2014: 506}, 0),
    ("Basket Orders 2013",
     'EVALUATE CALCULATETABLE(SUMMARIZECOLUMNS(\'Basket Type\'[Basket Type], "v", [Basket Orders]), \'Date\'[Year] = 2013)',
     "Basket Type[Basket Type]", {"Bike only": 1205, "Bike + add-on": 8501, "Add-on only": 11581}, 0),
    ("Basket Sales 2013",
     'EVALUATE CALCULATETABLE(SUMMARIZECOLUMNS(\'Basket Type\'[Basket Type], "v", [Basket Sales]), \'Date\'[Year] = 2013)',
     "Basket Type[Basket Type]", {"Bike only": 1847679, "Bike + add-on": 13910920, "Add-on only": 586279}, 0),
    ("Basket Orders 2012",
     'EVALUATE CALCULATETABLE(SUMMARIZECOLUMNS(\'Basket Type\'[Basket Type], "v", [Basket Orders]), \'Date\'[Year] = 2012)',
     "Basket Type[Basket Type]", {"Bike only": 3207, "Bike + add-on": 62}, 0),
    ("Age Band Sales",
     'EVALUATE SUMMARIZECOLUMNS(\'Age Band\'[Age Band], "v", [Age Band Sales])',
     "Age Band[Age Band]", {"Under 35": 7745490, "35 to 44": 10751050, "45 to 54": 6811410,
                            "55 to 64": 3076631, "65 and over": 912722, "Unknown": 58947}, 0),
    ("Age Band Buyers",
     'EVALUATE SUMMARIZECOLUMNS(\'Age Band\'[Age Band], "v", [Age Band Buyers])',
     "Age Band[Age Band]", {"Under 35": 4967, "35 to 44": 6372, "45 to 54": 4300,
                            "55 to 64": 2440, "65 and over": 1062, "Unknown": 31}, 0),
    ("Add-on buyers and returns, all dates",
     'EVALUATE ROW("b",[Add-on Buyers],"r",[Add-on Buyers Returned],"p",[Add-on Return Rate])',
     None, {"[b]": 17026, "[r]": 2766, "[p]": 2766 / 17026}, 0.000001),
    ("Basket Orders, two types selected, 2013",
     'EVALUATE ROW("v", CALCULATE([Basket Orders], \'Date\'[Year] = 2013, '
     '\'Basket Type\'[Basket Type] IN {"Bike only", "Bike + add-on"}))',
     None, {"[v]": 9706}, 0),
    ("Age Band Sales, two bands selected",
     'EVALUATE ROW("v", CALCULATE([Age Band Sales], \'Age Band\'[Age Band] IN {"Under 35", "35 to 44"}))',
     None, {"[v]": 18496540}, 0),
    ("Age Band Sales, no band filter equals Sales",
     'EVALUATE ROW("v", [Age Band Sales])',
     None, {"[v]": 29356250}, 0),
    ("New Buyers, Jan and Mar 2013 only (gap in dates)",
     'EVALUATE ROW("v", CALCULATE([New Buyers], \'Date\'[Year] = 2013, \'Date\'[Month Name] IN {"January", "March"}))',
     None, {"[v]": 1489}, 0),
    ("Units, all dates (Q15)",
     'EVALUATE ROW("v", [Units])', None, {"[v]": 60423}, 0),
    ("All-date ratios and repeat buyer sales",
     'EVALUATE ROW("spb",[Sales per Buyer],"lpo",[Lines per Order],"repeat",[Repeat Buyer Sales])',
     None, {"[spb]": 29356250 / 18484, "[lpo]": 60398 / 27659,
            "[repeat]": 29356250 - 6747035}, 1e-8),
    ("Sales Prior Year by year",
     """EVALUATE SUMMARIZECOLUMNS('Date'[Year], TREATAS({2010,2011,2012,2013,2014},'Date'[Year]),
                                 "keep", 1, "v", [Sales Prior Year])""",
     "Date[Year]", {2010: None, 2011: 43419, 2012: 7075088, 2013: 5842231, 2014: 16344878}, 0),
    ("Orders Prior Year by year",
     """EVALUATE SUMMARIZECOLUMNS('Date'[Year], TREATAS({2010,2011,2012,2013,2014},'Date'[Year]),
                                 "keep", 1, "v", [Orders Prior Year])""",
     "Date[Year]", {2010: None, 2011: 14, 2012: 2216, 2013: 3269, 2014: 21287}, 0),
    ("Sales YoY coverage by year",
     """EVALUATE SUMMARIZECOLUMNS('Date'[Year], TREATAS({2010,2011,2012,2013,2014},'Date'[Year]),
                                 "keep", 1, "v", [Sales YoY %])""",
     "Date[Year]", {2010: None, 2011: None, 2012: 5842231 / 7075088 - 1,
                    2013: 16344878 / 5842231 - 1, 2014: None}, 1e-8),
    ("Orders YoY coverage by year",
     """EVALUATE SUMMARIZECOLUMNS('Date'[Year], TREATAS({2010,2011,2012,2013,2014},'Date'[Year]),
                                 "keep", 1, "v", [Orders YoY %])""",
     "Date[Year]", {2010: None, 2011: None, 2012: 3269 / 2216 - 1,
                    2013: 21287 / 3269 - 1, 2014: None}, 1e-8),
    ("Buyers Prior Year coverage by year",
     """EVALUATE SUMMARIZECOLUMNS('Date'[Year], TREATAS({2010,2011,2012,2013,2014},'Date'[Year]),
                                 "keep", 1, "v", [Buyers Prior Year])""",
     "Date[Year]", {2010: None, 2011: None, 2012: 2216, 2013: 3255, 2014: None}, 0),
    ("Sales per Order Prior Year coverage by year",
     """EVALUATE SUMMARIZECOLUMNS('Date'[Year], TREATAS({2010,2011,2012,2013,2014},'Date'[Year]),
                                 "keep", 1, "v", [Sales per Order Prior Year])""",
     "Date[Year]", {2010: None, 2011: None, 2012: 7075088 / 2216, 2013: 5842231 / 3269, 2014: None}, 1e-8),
    ("Disjoint January and March 2013 comparison (Q15)",
     """EVALUATE CALCULATETABLE(
         ROW("sales_py",[Sales Prior Year],"orders_py",[Orders Prior Year],
             "sales_yoy",[Sales YoY %],"orders_yoy",[Orders YoY %],
             "buyers_py",[Buyers Prior Year],"aov_py",[Sales per Order Prior Year]),
         TREATAS({DATE(2013,1,1),DATE(2013,3,1)}, 'Date'[Month Start]))""",
     None, {"[sales_py]": 868841, "[orders_py]": 464,
            "[sales_yoy]": 1907490 / 868841 - 1, "[orders_yoy]": 2322 / 464 - 1,
            "[buyers_py]": 464, "[aov_py]": 868841 / 464}, 1e-8),
    ("Bikes with only prior-year activity in a covered period (Q15)",
     """EVALUATE CALCULATETABLE(
         ROW("sales",[Sales],"orders",[Orders],"sales_py",[Sales Prior Year],"orders_py",[Orders Prior Year],
             "sales_yoy",[Sales YoY %],"orders_yoy",[Orders YoY %],
             "buyers_py",[Buyers Prior Year],"aov_py",[Sales per Order Prior Year]),
         DATESBETWEEN('Date'[Date], DATE(2014,1,1), DATE(2014,1,28)), Product[Category] = "Bikes")""",
     None, {"[sales]": None, "[orders]": None, "[sales_py]": 761272, "[orders_py]": 454,
            "[sales_yoy]": None, "[orders_yoy]": None, "[buyers_py]": None, "[aov_py]": None}, 0),
    ("Buyer rank axis points",
     """EVALUATE ROW("count", DISTINCTCOUNT('Buyer Rank'[Buyer Rank Percent]),
                     "min", MIN('Buyer Rank'[Buyer Rank Percent]), "max", MAX('Buyer Rank'[Buyer Rank Percent]))""",
     None, {"[count]": 101, "[min]": 0, "[max]": 100}, 0),
    ("Pareto endpoints and 20% cutoff, all dates",
     """EVALUATE SUMMARIZECOLUMNS('Buyer Rank'[Buyer Rank Percent],
         TREATAS({0,20,100}, 'Buyer Rank'[Buyer Rank Percent]), "v", [Cumulative Sales Share by Buyer Rank])""",
     "Buyer Rank[Buyer Rank Percent]", {0: 0, 20: 19491417 / 29356250, 100: 1}, 1e-8),
    ("Pareto 50% cutoff, 2013 Bikes (Q16)",
     """EVALUATE CALCULATETABLE(ROW("v", [Cumulative Sales Share by Buyer Rank]),
         'Date'[Year] = 2013, Product[Category] = "Bikes", 'Buyer Rank'[Buyer Rank Percent] = 50)""",
     None, {"[v]": 0.75644442088155}, 1e-8),
    ("Pareto blank without one rank or any buyers",
     """EVALUATE ROW("no_rank", [Cumulative Sales Share by Buyer Rank],
         "no_buyers", CALCULATE([Cumulative Sales Share by Buyer Rank],
             'Date'[Year] = 2011, Product[Category] = "Accessories", 'Buyer Rank'[Buyer Rank Percent] = 20))""",
     None, {"[no_rank]": None, "[no_buyers]": None}, 0),
    ("Basket Sales per Order by type, 2013",
     """EVALUATE SUMMARIZECOLUMNS('Basket Type'[Basket Type], TREATAS({2013},'Date'[Year]),
                                 "v", [Basket Sales per Order])""",
     "Basket Type[Basket Type]", {"Bike only": 1847679 / 1205, "Bike + add-on": 13910920 / 8501,
                                 "Add-on only": 586279 / 11581}, 1e-8),
    ("Cross-slicers, Age Band x Basket Type, 2013 (Q13 and Q14)",
     """EVALUATE CALCULATETABLE(
         ROW("age_sales",[Age Band Sales],"age_buyers",[Age Band Buyers],"basket_orders",[Basket Orders],
             "basket_sales",[Basket Sales],"basket_aov",[Basket Sales per Order],"sales",[Sales]),
         'Date'[Year] = 2013, 'Age Band'[Age Band] = "Under 35", 'Basket Type'[Basket Type] = "Bike only")""",
     None, {"[age_sales]": 3656242, "[age_buyers]": 4426, "[basket_orders]": 1205,
            "[basket_sales]": 1847679, "[basket_aov]": 1847679 / 1205, "[sales]": 16344878}, 1e-8),
    ("Unfiltered basket and age measures",
     """EVALUATE ROW("age_sales",[Age Band Sales],"age_buyers",[Age Band Buyers],
                     "basket_orders",[Basket Orders],"basket_sales",[Basket Sales],"basket_aov",[Basket Sales per Order])""",
     None, {"[age_sales]": 29356250, "[age_buyers]": 18484, "[basket_orders]": 27659,
            "[basket_sales]": 29356250, "[basket_aov]": 29356250 / 27659}, 1e-8),
    ("Undated bucket",
     """EVALUATE CALCULATETABLE(
         ROW("sales",[Sales],"orders",[Orders],"lines",[Sales Lines],"buyers",[Buyers],"age_sales",[Age Band Sales],
             "age_buyers",[Age Band Buyers],"sales_py",[Sales Prior Year],"orders_py",[Orders Prior Year],
             "sales_yoy",[Sales YoY %],"orders_yoy",[Orders YoY %],
             "buyers_py",[Buyers Prior Year],"aov_py",[Sales per Order Prior Year]),
         TREATAS({BLANK()}, 'Date'[Date]), 'Age Band'[Age Band] = "Unknown")""",
     None, {"[sales]": 4992, "[orders]": 15, "[lines]": 19, "[buyers]": 15, "[age_sales]": 4992,
            "[age_buyers]": 15, "[sales_py]": None, "[orders_py]": None,
            "[sales_yoy]": None, "[orders_yoy]": None, "[buyers_py]": None, "[aov_py]": None}, 0),
    ("Empty grouped result",
     """EVALUATE SUMMARIZECOLUMNS(Product[Category], TREATAS({2011},'Date'[Year]),
                                 TREATAS({"Accessories"},Product[Category]), "v", [Sales])""",
     "Product[Category]", {}, 0),
    ("Empty slice returns blanks",
     """EVALUATE CALCULATETABLE(
         ROW("sales",[Sales],"orders",[Orders],"buyers",[Add-on Buyers],"rate",[Add-on Return Rate],
             "top",[Top 20% Buyers Sales %]),
         'Date'[Year] = 2011, Product[Category] = "Accessories")""",
     None, {"[sales]": None, "[orders]": None, "[buyers]": None, "[rate]": None, "[top]": None}, 0),
]


def close(actual, expected, tolerance) -> bool:
    if actual is None or expected is None:
        return actual is expected
    return abs(float(actual) - float(expected)) <= tolerance


def compare(rows, key, expected, tolerance):
    if key is None:
        if len(rows) != 1:
            return [f"expected one row, got {len(rows)}"]
        actual = rows[0]
    else:
        if any(key not in row or "[v]" not in row for row in rows):
            return [f"missing group or value column ({key}, [v])"]
        actual = {row[key]: row["[v]"] for row in rows}
        if len(actual) != len(rows):
            return ["duplicate group rows"]
    if actual.keys() != expected.keys():
        missing = sorted(expected.keys() - actual.keys(), key=repr)
        extra = sorted(actual.keys() - expected.keys(), key=repr)
        return [f"missing keys {missing!r}, unexpected keys {extra!r}"]
    failures = []
    for name, value in expected.items():
        if value == TODO_FROM_LIVE:
            failures.append(f"{name} needs {TODO_FROM_LIVE} from SQL (DAX returned {actual[name]!r})")
        elif not close(actual[name], value, tolerance):
            failures.append(f"{name} got {actual[name]!r} expected {value!r}")
    return failures


def main() -> int:
    checks = CHECKS.copy()
    failed = 0
    if NO_RETURN_CUSTOMER_KEY == TODO_FROM_LIVE:
        print(f"FAIL  Zero-return cohort and one-buyer Top 20%: {TODO_FROM_LIVE} customer key from SQL 04")
        failed += 1
    else:
        checks.append((
            "Zero-return cohort and one-buyer Top 20%",
            f"""EVALUATE CALCULATETABLE(
                ROW("buyers",[Add-on Buyers],"returned",[Add-on Buyers Returned],
                    "rate",[Add-on Return Rate],"top",[Top 20% Buyers Sales %]),
                Sales[customer_key] = {int(NO_RETURN_CUSTOMER_KEY)})""",
            None, {"[buyers]": 1, "[returned]": None, "[rate]": 0, "[top]": 1}, 0,
        ))
    access_token = token()
    passed = 0
    for name, dax, key, expected, tolerance in checks:
        try:
            errors = compare(run(dax, access_token), key, expected, tolerance)
        except Exception as exc:
            errors = [f"query or comparison error {exc}"]
        if errors:
            failed += 1
            print(f"FAIL  {name}: " + "; ".join(errors))
        else:
            passed += 1
            print(f"PASS  {name} ({len(expected)} values)")

    total = passed + failed
    if failed:
        print(f"{failed} OF {total} CHECKS FAILED")
        return 1
    print(f"ALL {total} CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
