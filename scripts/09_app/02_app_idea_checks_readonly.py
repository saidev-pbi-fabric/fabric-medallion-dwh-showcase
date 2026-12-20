"""
02_app_idea_checks_readonly.py
What:     Read-only data checks for two Fabric app ideas on sm_dwh_sales:
          A) bundle map: which add-on subcategories sell in the same order as which bike subcategory (2013);
          B) buyer journey: 2013 new buyers by first-order basket, and whether they came back.
          Pulls order-level lines through executeQueries, aggregates in memory, prints and saves
          aggregates only (no customer or order rows are saved).
Needs:    Azure CLI signed in; Python 3 standard library. Same endpoint as 01_app_data_checks_readonly.py.
Run:      python scripts/09_app/02_app_idea_checks_readonly.py
Expected: row counts, attach rates, top pairs, journey counts; saved to docs/notes/fabric-app-idea-data.json.
"""
import collections
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import importlib.util

spec = importlib.util.spec_from_file_location("chk1", pathlib.Path(__file__).parent / "01_app_data_checks_readonly.py")
chk1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chk1)

OUT = pathlib.Path("docs/notes/fabric-app-idea-data.json")

# Distinct order x subcategory lines with a date, all years (customer key and date needed for journeys).
LINES = """
EVALUATE
SUMMARIZECOLUMNS (
    Sales[customer_key], Sales[Order Number], Sales[order_date],
    Product[Category], Product[Subcategory],
    FILTER ( ALL ( Sales[order_date] ), NOT ISBLANK ( Sales[order_date] ) ),
    "Amt", [Sales]
)
"""


def col(r, name):
    for k, v in r.items():
        if k.endswith("[" + name + "]"):
            return v
    raise KeyError(name)


def main() -> None:
    tok = chk1.token()
    rows = chk1.run(LINES, tok)
    print(f"lines returned: {len(rows)}")

    orders = collections.defaultdict(lambda: {"cust": None, "date": None, "subs": set(), "cats": set(), "amt": 0.0})
    for r in rows:
        o = orders[col(r, "Order Number")]
        o["cust"] = col(r, "customer_key")
        o["date"] = col(r, "order_date")[:10]
        o["subs"].add((col(r, "Category"), col(r, "Subcategory")))
        o["cats"].add(col(r, "Category"))
        o["amt"] += col(r, "Amt") or 0

    # A) bundle map, 2013 orders
    o13 = [o for o in orders.values() if o["date"].startswith("2013")]
    bike_orders = collections.Counter()
    pair = collections.Counter()
    attach_by_bike = collections.Counter()
    for o in o13:
        bikes = {s for c, s in o["subs"] if c == "Bikes"}
        addons = {s for c, s in o["subs"] if c != "Bikes"}
        for b in bikes:
            bike_orders[b] += 1
            if addons:
                attach_by_bike[b] += 1
            for a in addons:
                pair[(b, a)] += 1
    addon_subs = sorted({s for o in o13 for c, s in o["subs"] if c != "Bikes"})
    a_res = {
        "orders_2013": len(o13),
        "bike_subcategories": {b: {"orders": n, "attach_rate": round(attach_by_bike[b] / n, 3)} for b, n in bike_orders.items()},
        "addon_subcategory_count": len(addon_subs),
        "top_pairs": [{"bike": b, "addon": a, "orders": n, "share_of_bike_orders": round(n / bike_orders[b], 3)}
                      for (b, a), n in pair.most_common(15)],
        "nonzero_pairs": len(pair),
        "possible_pairs": len(bike_orders) * len(addon_subs),
    }

    # B) buyer journey: first dated order per customer in 2013
    by_cust = collections.defaultdict(list)
    for num, o in orders.items():
        by_cust[o["cust"]].append((o["date"], num, o))
    journey = collections.Counter()
    second = collections.Counter()
    for cust, lst in by_cust.items():
        lst.sort(key=lambda t: (t[0], t[1]))
        first_date, _, first = lst[0]
        if not first_date.startswith("2013"):
            continue
        has_bike = "Bikes" in first["cats"]
        has_addon = any(c != "Bikes" for c in first["cats"])
        basket = "Bike + add-on" if has_bike and has_addon else ("Bike only" if has_bike else "Add-on only")
        later = [t for t in lst if t[0] > first_date]
        came_back = "came back" if later else "did not come back"
        journey[(basket, came_back)] += 1
        if later:
            s = later[0][2]
            sb = "Bike" if "Bikes" in s["cats"] else "Add-on only"
            second[(basket, sb)] += 1
    b_res = {
        "new_buyers_2013_first_basket_x_return": [{"first_basket": k[0], "result": k[1], "buyers": n} for k, n in sorted(journey.items())],
        "second_order_type": [{"first_basket": k[0], "second_order": k[1], "buyers": n} for k, n in sorted(second.items())],
    }

    # C) robustness checks asked by the adversarial review
    cats = sorted({c for o in orders.values() for c in o["cats"]})
    conflicts = 0
    seen = {}
    for r in rows:
        k = col(r, "Order Number")
        v = (col(r, "customer_key"), col(r, "order_date")[:10])
        if k in seen and seen[k] != v:
            conflicts += 1
        seen[k] = v
    # Fixed 3-month window: buyers whose first dated order is 2013-01-01..2013-10-28 (data ends 2014-01-28).
    import datetime as dt
    win = collections.Counter()
    ever_bike_later = collections.Counter()
    cell_flow = collections.Counter()
    for cust, lst in by_cust.items():
        lst.sort(key=lambda t: (t[0], t[1]))
        first_date, _, first = lst[0]
        if not first_date.startswith("2013"):
            continue
        has_bike = "Bikes" in first["cats"]
        has_addon = any(c != "Bikes" for c in first["cats"])
        basket = "Bike + add-on" if has_bike and has_addon else ("Bike only" if has_bike else "Add-on only")
        later = [t for t in lst if t[0] > first_date]
        if basket == "Add-on only":
            ever_bike_later["any_later_order_with_bike" if any("Bikes" in t[2]["cats"] for t in later) else "never_bike_later"] += 1
        # Cell journey: first order held Touring Bikes and Helmets.
        if ("Bikes", "Touring Bikes") in first["subs"] and ("Accessories", "Helmets") in first["subs"]:
            cell_flow["came back" if later else "did not come back"] += 1
        fd = dt.date.fromisoformat(first_date)
        if fd <= dt.date(2013, 10, 28):
            limit = fd + dt.timedelta(days=90)
            back = any(dt.date.fromisoformat(t[0]) <= limit for t in later)
            win[(basket, "came back within 90 days" if back else "not within 90 days")] += 1
    c_res = {
        "categories": cats,
        "order_numbers_with_conflicting_customer_or_date": conflicts,
        "fixed_90_day_window_first_order_by_2013_10_28": [{"first_basket": k[0], "result": k[1], "buyers": n} for k, n in sorted(win.items())],
        "addon_only_first_buyers_any_later_bike": dict(ever_bike_later),
        "cell_touring_helmets_first_order_flow": dict(cell_flow),
    }

    res = {"A_bundle_map": a_res, "B_buyer_journey": b_res, "C_robustness": c_res}
    print(json.dumps(res, indent=1))
    OUT.write_text(json.dumps(res, indent=1), encoding="utf-8")


if __name__ == "__main__":
    main()
