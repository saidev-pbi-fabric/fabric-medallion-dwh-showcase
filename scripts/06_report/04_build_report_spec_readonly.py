"""
04_build_report_spec_readonly.py
What:     Builds the report spec for all 4 pages from two inputs, with no
          hand editing of the output:
            docs/report-build/contract/mockup_extract.json  (visual boxes and spec rows)
            docs/report-build/contract/live_values.json     (expected numbers from the live model)
          Writes docs/report-build/contract/report_spec.json (the machine-readable spec)
          and docs/report-build/contract/report_spec.md (a short table per page for people).
          Fails if a mock-up visual has no spec entry, or a spec entry has no mock-up visual.
          Does not call Fabric.
Needs:    01_extract_mockup_readonly.py and 02_check_mockup_numbers_readonly.py run first
          (they refresh the two input files). Python 3 standard library.
Run:      python scripts/06_report/04_build_report_spec_readonly.py
Expected: prints visual counts per page and "SPEC OK". Exit code 1 on a coverage gap.
"""
import json
import pathlib
import re
import sys

C = pathlib.Path("docs/report-build/contract")
HTML = pathlib.Path("docs/mockups/sales_review_mockup.html")
EX = json.loads((C / "mockup_extract.json").read_text(encoding="utf-8"))
LV = json.loads((C / "live_values.json").read_text(encoding="utf-8"))
CANVAS = {"width": 1280, "height": 720}

# Spec row name -> list of mock-up visual indexes on that page (None = no canvas box).
# Slicers and the Back button sit in the page header; their boxes come from the mock-up CSS.
HEADER_BOXES = {
    (1, "Year slicer"): {"x": 930, "y": 8, "w": 150, "h": 36},
    (1, "Country slicer"): {"x": 1100, "y": 8, "w": 164, "h": 36},
    (4, "Back button"): {"x": 1100, "y": 10, "w": 164, "h": 32},
    (1, "Page navigator"): {"x": 640, "y": 10, "w": 276, "h": 32},
    (2, "Page navigator"): {"x": 640, "y": 10, "w": 276, "h": 32},
    (3, "Page navigator"): {"x": 640, "y": 10, "w": 276, "h": 32},
}
VISUAL_MAP = {
    1: {"Sales card": [0], "Orders card": [1], "Buyers card": [2], "Sales per Order card": [3],
        "Sales by Month and Year": [4], "Basket Orders by Year and Basket Type": [5], "What changed": [6]},
    2: {"Sales Change by Country": [0], "Sales Change by Category": [1], "Markets 2013": [2],
        "Top 10 Products by Sales": [3], "Reading the growth": [4]},
    3: {"Repeat Buyers, Repeat Buyer Sales %, Top 20% Buyers Sales %": [0, 1, 3], "Add-on Return Rate": [2],
        "New Buyers by First Order Year": [4], "Sales and Buyers by Age Band": [5],
        "Cumulative Sales Share by Buyer Rank": [6], "Customers by Sales": [7], "Reading the customers": [8]},
    4: {"Header cards (6)": [0, 1, 2, 3, 4, 5], "Orders of this customer": [6], "Sales by Order": [7]},
}
PAGE_LEVEL = {(4, "Page setting")}  # a page setting, not a canvas visual
EXTRA_TEXT_BOX = {4: ("How this page works", 8)}  # on the mock-up canvas, missing from its spec table


def subtitles():
    t = HTML.read_text(encoding="utf-8")
    return [x.strip() for x in re.findall(r'<div class="ps">([^<]*)</div>', t)]


SUBTITLES = subtitles()


def model_fields():
    """Table -> set of column and measure names, read from the model TMDL in the repo."""
    out = {}
    for f in pathlib.Path("fabric/sm_dwh_sales.SemanticModel/definition/tables").glob("*.tmdl"):
        names = set()
        for line in f.read_text(encoding="utf-8").splitlines():
            m = re.match(r"^\t(?:column|measure) ('([^']+)'|([^ =]+))", line)
            if m:
                names.add(m.group(2) or m.group(3))
        out[f.stem] = names
    return out


MODEL = model_fields()


def pareto_points():
    return {int(g(r, "Buyer Rank Percent")): g(r, "v") for r in LV["Pareto curve: all 21 ranks, vertices in order"]}


def g(row, name):
    for k, v in row.items():
        if k.endswith("[" + name + "]") or k == name:
            return v
    raise KeyError(name)


def live(name):
    return LV[name]


def box_of(page, idx):
    b = EX[page - 1]["visuals"][idx]["box"]
    return {"x": b["left"], "y": b["top"], "w": b["width"], "h": b["height"]}


def expected(page, name):
    """Expected values for a visual, taken from the live model. Missing key = no checked numbers."""
    if page == 1:
        if name.endswith(" card"):
            x = live("cards 2013 and 2012 values")[0]
            m = {"Sales card": ("s", "sp"), "Orders card": ("o", "op"), "Buyers card": ("b", "bp"),
                 "Sales per Order card": ("p", "pp")}[name]
            cur, py = x["[" + m[0] + "]"], x["[" + m[1] + "]"]
            return {"year": 2013, "value": cur, "prior_year": py, "change_vs_prior_year": round(cur / py - 1, 4)}
        if name == "Sales by Month and Year":
            return {"cells": [{"year": g(r, "Year"), "month": g(r, "Month Name"), "sales": g(r, "s"), "orders": g(r, "o")}
                              for r in sorted(live("monthly sales and orders 2011-2013"),
                                              key=lambda r: (g(r, "Year"), g(r, "Month Name")))],
                    "year_totals": {str(g(r, "Year")): g(r, "s") for r in live("sales by year (matrix totals)")}}
        if name == "Basket Orders by Year and Basket Type":
            return {"rows": [{"year": g(r, "Year"), "basket_type": g(r, "Basket Type"), "orders": g(r, "v")}
                             for r in live("basket orders by year")]}
    if page == 2:
        if name == "Sales Change by Country":
            rows = live("sales by country 2012 and 2013, change")
            return {"start_2012": sum((g(r, "a") or 0) for r in rows), "end_2013": sum((g(r, "b") or 0) for r in rows),
                    "steps": [{"country": g(r, "Country"), "change": (g(r, "b") or 0) - (g(r, "a") or 0)} for r in rows]}
        if name == "Sales Change by Category":
            rows = [r for r in live("sales by category 2012 and 2013, change") if g(r, "Category") != "n/a"]
            return {"start_2012": sum((g(r, "a") or 0) for r in rows), "end_2013": sum((g(r, "b") or 0) for r in rows),
                    "steps": [{"category": g(r, "Category"), "change": (g(r, "b") or 0) - (g(r, "a") or 0)} for r in rows]}
        if name == "Markets 2013":
            rows = [r for r in live("bubble 2013: buyers, sales per buyer, sales by country") if g(r, "Country") != "n/a"]
            return {"points": [{"country": g(r, "Country"), "buyers": g(r, "b"), "sales_per_buyer": round(g(r, "p")),
                                "sales": g(r, "s")} for r in rows],
                    "average_lines": {"buyers": round(sum(g(r, "b") for r in rows) / len(rows)),
                                      "sales_per_buyer": round(sum(g(r, "p") for r in rows) / len(rows)),
                                      "note": "mean of the six plotted countries (Analytics pane average line)"}}
        if name == "Top 10 Products by Sales":
            return {"rows": [{"rank": i, "product": g(r, "Product Name"), "category": g(r, "Category"),
                              "sales": g(r, "s"), "sales_share": round(g(r, "sh"), 4)}
                             for i, r in enumerate(live("top 10 products by sales, every row in order"), 1)]}
    if page == 3:
        if name.startswith("Repeat Buyers"):
            x = live("customer cards (all dates)")[0]
            return {"Repeat Buyers": x["[r]"], "Repeat Buyer Sales %": round(x["[rs]"], 4),
                    "Top 20% Buyers Sales %": round(x["[t]"], 4)}
        if name == "Add-on Return Rate":
            x = live("customer cards (all dates)")[0]
            return {"Add-on Return Rate": round(x["[a]"], 4), "Add-on Buyers": x["[ab]"], "Add-on Buyers Returned": x["[ar]"]}
        if name == "New Buyers by First Order Year":
            return {"rows": [{"year": g(r, "Year"), "new_buyers": g(r, "v")}
                             for r in live("new buyers by first order year") if g(r, "Year") is not None]}
        if name == "Sales and Buyers by Age Band":
            return {"rows": [{"age_band": g(r, "Age Band"), "sales": g(r, "s"), "buyers": g(r, "b")}
                             for r in live("age band sales and buyers")]}
        if name == "Cumulative Sales Share by Buyer Rank":
            return {"curve_points": {str(k): round(v, 4) for k, v in sorted(pareto_points().items())}}
        if name == "Customers by Sales":
            rows = live("customers by sales, top 8, every row in order (tie: Customer Number ascending)")
            return {"sort": "Sales descending. Customers with equal sales are compared as a group (decision D3).",
                    "rows": [{"customer_number": g(r, "Customer Number"), "sales": g(r, "s"), "orders": g(r, "o")} for r in rows]}
    if page == 4:
        h = live("customer AW00012132 header")[0]
        if name == "Header cards (6)":
            return {"customer_number": "AW00012132", "country": h["[c]"], "orders": h["[o]"], "sales": h["[s]"],
                    "first_order": h["[f]"], "last_order": h["[l]"]}
        orders = live("customer AW00012132 orders, every row")
        if name == "Orders of this customer":
            return {"rows": [{"order_number": g(r, "Order Number"), "order_date": g(r, "d"), "sales_lines": g(r, "l"), "sales": g(r, "s")} for r in orders],
                    "total_sales_lines": sum(g(r, "l") for r in orders), "total_sales": sum(g(r, "s") for r in orders)}
        if name == "Sales by Order":
            return {"bars": [{"order_number": g(r, "Order Number"), "sales": g(r, "s")} for r in orders]}
    return None


def colours():
    t = HTML.read_text(encoding="utf-8")
    root = re.search(r":root\{([^}]*)\}", t).group(1) + ";"
    tok = dict(re.findall(r"--([a-z]+):\s*([^;]+?)\s*;", root.replace("\n", " ")))
    fonts = {"heading": tok.pop("hf", ""), "body": tok.pop("bf", "")}
    good = sorted(set(re.findall(r'class="dl" style="color:(#[0-9a-fA-F]{6})', t)))
    series = [c for c, _ in sorted(((c, t.count('fill="' + c + '"')) for c in ("#4c6ee6", "#17171c", "#d94f30")), key=lambda p: -p[1])]
    return {"tokens": tok, "fonts": fonts, "change_indicator_colours_seen": good, "chart_fill_colours_most_used_first": series}


def main():
    pages_out = []
    problems = []
    for pno, page in enumerate(EX, 1):
        title = page["title"].strip().split(": ", 1)[1]
        hdr = next(i for i, r in enumerate(page["spec"]) if r and r[0] == "Visual")
        rows = page["spec"][hdr + 1:]
        used = set()
        vis = []
        for r in rows:
            name, vtype, fields, filters, interaction, question = (r + [""] * 6)[:6]
            entry = {"id": f"p{pno}-" + re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-"),
                     "name": name, "power_bi_visual_type": vtype, "fields_and_measures": fields,
                     "filters": filters, "interaction": interaction, "question": question}
            if (pno, name) in PAGE_LEVEL:
                entry["level"] = "page setting"
            elif (pno, name) in HEADER_BOXES:
                entry["boxes"] = [HEADER_BOXES[(pno, name)]]
                entry["place"] = "page header"
            elif name in VISUAL_MAP[pno]:
                idx = VISUAL_MAP[pno][name]
                used.update(idx)
                entry["boxes"] = [{**box_of(pno, i), "id": entry["id"] + (f"-{n}" if len(idx) > 1 else ""),
                                   "label": page["visuals"][i]["text"][1] if len(page["visuals"][i]["text"]) > 1 else ""}
                                  for n, i in enumerate(idx, 1)]
                entry["mockup_text"] = [" / ".join(page["visuals"][i]["text"]) for i in idx]
            else:
                problems.append(f"page {pno}: spec row '{name}' has no mock-up visual mapping")
            exp = expected(pno, name)
            if exp is not None:
                entry["expected"] = exp
            vis.append(entry)
        if pno in EXTRA_TEXT_BOX:
            nm, i = EXTRA_TEXT_BOX[pno]
            used.add(i)
            vis.append({"id": f"p{pno}-" + re.sub(r"[^a-z0-9]+", "-", nm.lower()).strip("-"), "name": nm,
                        "power_bi_visual_type": "Text box (static text)", "fields_and_measures": "None. Static text.",
                        "filters": "None", "interaction": "None", "question": "4", "boxes": [box_of(pno, i)],
                        "mockup_text": [" / ".join(page["visuals"][i]["text"])],
                        "note": "On the mock-up canvas but missing from its spec table. Added here."})
        for e in vis:
            for m in re.finditer(r"\b(Sales|Orders) PY\b", e["fields_and_measures"]):
                problems.append(f"page {pno}: '{e['name']}' says '{m.group(0)}'. The model measure is '{m.group(1)} Prior Year'")
        for e in vis:
            for tbl, cols in MODEL.items():
                for m in re.finditer(re.escape(tbl) + r"\[([^\]]+)\]", e["fields_and_measures"] + " " + e["filters"]):
                    if m.group(1) not in cols:
                        problems.append(f"page {pno}: '{e['name']}' uses {tbl}[{m.group(1)}], which is not in the model")
        boxes = [(e["id"], b) for e in vis for b in e.get("boxes", []) if e.get("place") != "page header"]
        for _, b in boxes:
            if b["x"] < 0 or b["y"] < 0 or b["x"] + b["w"] > CANVAS["width"] or b["y"] + b["h"] > CANVAS["height"]:
                problems.append(f"page {pno}: box {b} leaves the {CANVAS['width']}x{CANVAS['height']} canvas")
        for i in range(len(boxes)):
            for j in range(i + 1, len(boxes)):
                a, c = boxes[i][1], boxes[j][1]
                if a["x"] < c["x"] + c["w"] and c["x"] < a["x"] + a["w"] and a["y"] < c["y"] + c["h"] and c["y"] < a["y"] + a["h"]:
                    problems.append(f"page {pno}: {boxes[i][0]} overlaps {boxes[j][0]}")
        missing = [i for i in range(len(page["visuals"])) if i not in used]
        if missing:
            problems.append(f"page {pno}: mock-up visuals {missing} have no spec entry")
        pages_out.append({"number": pno, "name": title, "canvas": CANVAS,
                          "hidden": pno == 4, "drill_through_field": "Customer[Customer Number]" if pno == 4 else None,
                          "header": {"title": title, "subtitle": SUBTITLES[pno - 1], "bar_height": 52}, "visuals": vis})

    spec = {
        "report": "rpt_dwh_sales", "bound_to": {"semantic_model": "sm_dwh_sales",
                                                "id": "<MODEL_ID>", "mode": "Direct Lake"},
        "source_of_truth": "docs/mockups/sales_review_mockup.html (approved 4 pages) and live model values",
        "canvas": {**CANVAS, "background": "#eeece7", "visual_background": "#ffffff", "visual_border": "#d9d9dd", "corner_radius_px": 4},
        "theme": colours(),
        "pages": pages_out,
        "decisions": [
            {"id": "D1", "date": "2026-12-11", "decision": "Page navigator (3 buttons) in the header of pages 1 to 3. Page 4 hidden with a Back button."},
            {"id": "D2", "date": "2026-12-11", "decision": "Segoe UI for headings and body text, in the mock-up and the report."},
            {"id": "D3", "date": "2026-12-11", "decision": "Tie order accepted in the customers table. No sort measure. Tests compare tied customers as a group."},
            {"id": "D4", "date": "2026-12-11", "decision": "Pareto curve and bubble average lines redrawn from live values and checked."},
            {"id": "D5", "date": "2026-12-11", "decision": "Tooltip page dropped. The bubble chart uses the standard tooltip with four fields."},
        ],
        "open_decisions": [
            {"id": "D6", "topic": "Behaviour to settle in the build test", "detail": "Year slicer vs cards fixed to 2013; waterfall bindings (opening, per country change, closing); Age Band and Basket Type are disconnected tables, so their selections need logic in the target visuals; New Buyers year selection passes a calendar year, not a first order cohort; order dates need a sales-activity date, not plain Date[Date] min and max. The page 1 and page 4 build tests answer these."},
        ],
    }
    if problems:
        print("\n".join("GAP: " + x for x in problems))
        sys.exit(1)
    (C / "report_spec.json").write_text(json.dumps(spec, indent=1, ensure_ascii=False), encoding="utf-8")

    md = ["# Report spec summary (generated, do not edit)", "",
          "Source: report_spec.json. Canvas 1280 x 720. Boxes are x, y, width, height in pixels.", ""]
    for p in pages_out:
        md += [f"## Page {p['number']}: {p['name']}" + (" (hidden, drill-through)" if p["hidden"] else ""), "",
               "| Visual | Power BI type | Box(es) | Checked numbers |", "|---|---|---|---|"]
        for v in p["visuals"]:
            bx = "; ".join(f"{b['x']},{b['y']},{b['w']},{b['h']}" for b in v.get("boxes", [])) or "page level"
            md.append(f"| {v['name']} | {v['power_bi_visual_type']} | {bx} | {'yes' if 'expected' in v else 'no'} |")
        md.append("")
    md += ["## Open decisions", ""] + [f"- {d['id']} {d['topic']}: {d['detail']}" for d in spec["open_decisions"]]
    (C / "report_spec.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    for p in pages_out:
        print(f"page {p['number']} {p['name']}: {len(p['visuals'])} spec entries, "
              f"{sum('expected' in v for v in p['visuals'])} with checked numbers")
    if problems:
        print("\n".join("GAP: " + x for x in problems))
        sys.exit(1)
    print("SPEC OK")


if __name__ == "__main__":
    main()
