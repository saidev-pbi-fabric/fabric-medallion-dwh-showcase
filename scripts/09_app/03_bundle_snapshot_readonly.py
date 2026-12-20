"""
03_bundle_snapshot_readonly.py
What:     Builds the aggregate data snapshot for the Bundle and Return Explorer app from
          sm_dwh_sales (read-only executeQueries). Saves counts only: no customer keys,
          no order numbers, no names.
Needs:    Azure CLI signed in; Python 3 standard library; 01_app_data_checks_readonly.py
          (endpoint and token helpers) in this folder.
Run:      python scripts/09_app/03_bundle_snapshot_readonly.py
Expected: "lines: <n>", parity lines, then apps/bundle-explorer/data/snapshot.json.
"""
import collections
import datetime as dt
import importlib.util
import json
import pathlib

HERE = pathlib.Path(__file__).parent
src = HERE / "01_app_data_checks_readonly.py"
if not src.is_file():
    raise SystemExit(f"Missing {src.name}. Place it beside {pathlib.Path(__file__).name}.")
spec = importlib.util.spec_from_file_location("chk1", src)
chk1 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(chk1)

OUT = pathlib.Path("apps/bundle-explorer/data/snapshot.json")
DATA_END = dt.date(2014, 1, 28)
WINDOWS = (30, 60, 90, 180)

LINES = """
EVALUATE
SUMMARIZECOLUMNS (
    Sales[customer_key], Sales[Order Number], Sales[order_date],
    Customer[Country], Product[Category], Product[Subcategory],
    FILTER ( ALL ( Sales[order_date] ), NOT ISBLANK ( Sales[order_date] ) ),
    "Amt", [Sales]
)
"""
TOTALS = """
EVALUATE
SUMMARIZECOLUMNS ( 'Date'[Year], Customer[Country],
    "Sales", [Sales], "Orders", [Orders], "Buyers", [Buyers], "NewBuyers", [New Buyers] )
"""
TOTALS_YEAR = """
EVALUATE
SUMMARIZECOLUMNS ( 'Date'[Year], "Sales", [Sales], "Orders", [Orders], "Buyers", [Buyers], "NewBuyers", [New Buyers] )
"""


def col(r, name):
    for k, v in r.items():
        if k.endswith("[" + name + "]"):
            return v
    raise KeyError(name)


def main() -> None:
    tok = chk1.token()
    rows = chk1.run(LINES, tok)
    print(f"lines: {len(rows)}")
    orders = collections.defaultdict(lambda: {"cust": None, "date": None, "country": None, "subs": set(), "amt": 0.0})
    for r in rows:
        o = orders[col(r, "Order Number")]
        o["cust"] = col(r, "customer_key")
        o["date"] = col(r, "order_date")[:10]
        o["country"] = col(r, "Country")
        o["subs"].add((col(r, "Category"), col(r, "Subcategory")))
        o["amt"] += col(r, "Amt") or 0

    def bikes(o):
        return sorted({s for c, s in o["subs"] if c == "Bikes"})

    def addons(o):
        return sorted({s for c, s in o["subs"] if c != "Bikes"})

    # Grid: per year and country, orders per bike subcategory and per (bike, add-on) pair.
    bike_orders = collections.Counter()
    pair_orders = collections.Counter()
    pair_sales = collections.Counter()
    for o in orders.values():
        y = o["date"][:4]
        for b in bikes(o):
            bike_orders[(y, o["country"], b)] += 1
            for a in addons(o):
                pair_orders[(y, o["country"], b, a)] += 1
                pair_sales[(y, o["country"], b, a)] += o["amt"]

    # Journeys: buyers by first dated order (year, country, first basket, each bike x add-on pair held).
    by_cust = collections.defaultdict(list)
    for num, o in orders.items():
        by_cust[o["cust"]].append((o["date"], num, o))
    journey = collections.Counter()
    for lst in by_cust.values():
        lst.sort(key=lambda t: (t[0], t[1]))
        fdate, _, first = lst[0]
        fd = dt.date.fromisoformat(fdate)
        later = [t for t in lst if t[0] > fdate]
        b, a = bikes(first), addons(first)
        basket = "Bike + add-on" if b and a else ("Bike only" if b else "Add-on only")
        came_back = bool(later)
        later_bike = any(any(c == "Bikes" for c, _ in t[2]["subs"]) for t in later)
        observed = (DATA_END - fd).days
        # Orders are sorted, so only the first strictly later date matters.
        gap = (dt.date.fromisoformat(later[0][0]) - fd).days if later else None
        keys = [("basket", basket, "")] + [("pair", bb, aa) for bb in b for aa in a] + [("bike", bb, "") for bb in b]
        for kind, k1, k2 in keys:
            base = (fdate[:4], first["country"], kind, k1, k2)
            journey[base + ("buyers",)] += 1
            journey[base + ("came_back",)] += came_back
            journey[base + ("later_bike",)] += later_bike
            for days in WINDOWS:
                eligible = observed >= days
                journey[base + (f"eligible{days}",)] += eligible
                journey[base + (f"back{days}",)] += eligible and gap is not None and gap <= days

    totals = chk1.run(TOTALS, tok)
    totals_year = chk1.run(TOTALS_YEAR, tok)

    snap = {
        "meta": {"source": "sm_dwh_sales, read-only executeQueries", "built": dt.date.today().isoformat(),
                 "data_end": DATA_END.isoformat(), "later_order": "an order on a later date",
                 "addon": "Accessories or Clothing", "window_days": 90, "windows": WINDOWS,
                 "note": "Aggregates only. Undated lines (19) are excluded."},
        "bike_orders": [{"year": k[0], "country": k[1], "bike": k[2], "orders": n} for k, n in sorted(bike_orders.items())],
        "pairs": [{"year": k[0], "country": k[1], "bike": k[2], "addon": k[3], "orders": n,
                   "sales": round(pair_sales[k], 2)} for k, n in sorted(pair_orders.items())],
        "journeys": [],
        "model_totals": [{"year": col(r, "Year"), "country": col(r, "Country"), "sales": col(r, "Sales"),
                          "orders": col(r, "Orders"), "buyers": col(r, "Buyers"), "new_buyers": col(r, "NewBuyers")} for r in totals],
        "model_totals_year": [{"year": col(r, "Year"), "sales": col(r, "Sales"), "orders": col(r, "Orders"),
                               "buyers": col(r, "Buyers"), "new_buyers": col(r, "NewBuyers")} for r in totals_year],
    }
    jt = collections.defaultdict(dict)
    for k, n in journey.items():
        jt[k[:5]][k[5]] = n
    snap["journeys"] = [{"first_year": k[0], "country": k[1], "kind": k[2], "key1": k[3], "key2": k[4], **v}
                        for k, v in sorted(jt.items())]

    # Parity prints
    nb13 = sum(j["buyers"] for j in snap["journeys"] if j["first_year"] == "2013" and j["kind"] == "basket")
    model13 = next(r["new_buyers"] for r in snap["model_totals_year"] if r["year"] == 2013)
    print(f"parity new buyers 2013: snapshot {nb13} vs model {model13} -> {'PASS' if nb13 == model13 else 'FAIL'}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(snap, indent=1), encoding="utf-8")
    print(f"saved {OUT} ({len(snap['pairs'])} pair rows, {len(snap['journeys'])} journey rows)")


if __name__ == "__main__":
    main()
