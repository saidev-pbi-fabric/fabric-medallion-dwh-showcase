"""
47_apply_manual_and_navigator_WRITE.py
What:     (1) Copies the manual Summary edits made in the Fabric service into the repo report:
          built-in slicer titles (header on), white slicer outline, hidden separate label boxes,
          wider line chart and narrower basket chart. (2) Applies the same to the Growth page.
          (3) Replaces the hand-made page buttons with the built-in page navigator on both pages.
          WRITE: edits files under fabric/rpt_sales_review.Report only. It does not touch the service.
Needs:    Python 3 standard library; run from the repo root.
Run:      python scripts/06_report/47_apply_manual_and_navigator_WRITE.py
Expected: "ok" and the list of changed files. Exit 0.
"""
import json
import os
import pathlib

R = pathlib.Path("fabric/rpt_sales_review.Report/definition/pages")


def lit(v):
    return {"expr": {"Literal": {"Value": v}}}


def load(p):
    return json.loads(p.read_text(encoding="utf-8"))


def save(p, d):
    p.write_text(json.dumps(d, indent=2) + "\n", encoding="utf-8")
    print("changed", p.as_posix())


def vis(page, name):
    return R / page / "visuals" / name / "visual.json"


def slicer(page, name, title):
    p = vis(page, name)
    d = load(p)
    o = d["visual"]["objects"]
    o["header"] = [{"properties": {"show": lit("true"), "text": lit(f"'{title}'"), "textSize": lit("9D"),
                                   "fontFamily": lit("'Segoe UI'")}}]
    gen = o.setdefault("general", [{"properties": {}}])
    gen[0]["properties"]["outlineColor"] = {"solid": {"color": {"expr": {"ThemeDataColor": {"ColorId": 0, "Percent": 0}}}}}
    save(p, d)


def hide(page, name):
    p = vis(page, name)
    d = load(p)
    d["isHidden"] = True
    save(p, d)


def navigator(page, keep, drop):
    p = vis(page, keep)
    d = load(p)
    d["name"] = keep
    d["position"] = {"x": 632, "y": 22, "z": 1000, "height": 36, "width": 188, "tabOrder": 2000}
    sel = {"id": "selected"}
    d["visual"] = {
        "visualType": "pageNavigator",
        "objects": {
            "text": [{"properties": {"fontFamily": lit("'Segoe UI'"), "fontSize": lit("10D"),
                                      "fontColor": {"solid": {"color": lit("'#4b5565'")}}}},
                     {"properties": {"fontColor": {"solid": {"color": lit("'#1d5fa8'")}},
                                     "bold": lit("true")}, "selector": sel}],
            "fill": [{"properties": {"fillColor": {"solid": {"color": lit("'#ffffff'")}}}},
                     {"properties": {"fillColor": {"solid": {"color": lit("'#e8eff8'")}}}, "selector": sel}],
            "outline": [{"properties": {"show": lit("true"), "lineColor": {"solid": {"color": lit("'#d9d9dd'")}},
                                        "weight": lit("1D")}}],
        },
        "drillFilterOtherVisuals": True,
    }
    save(p, d)
    dd = R / page / "visuals" / drop
    try:
        (dd / "visual.json").unlink()
    except FileNotFoundError:
        pass
    try:
        os.rmdir(dd)          # OneDrive may block removing the empty folder; an empty folder is harmless
    except OSError as exc:
        print("empty folder left (harmless):", dd.as_posix(), exc.__class__.__name__)
    print("removed", dd.as_posix())


slicer("summary", "p1-year-slicer", "Year")
slicer("summary", "p1-country-slicer", "Country")
slicer("growth", "growth-year-slicer", "Year")
slicer("growth", "growth-country-slicer", "Country")
for pg in ("summary", "growth"):
    hide(pg, f"{pg}-year-label")
    hide(pg, f"{pg}-country-label")

# Summary charts as set by hand in the service
for name, x, w in (("summary-monthly", 16, 736), ("summary-basket", 768, 336)):
    p = vis("summary", name)
    d = load(p)
    d["position"].update(x=x, width=w)
    save(p, d)

navigator("summary", "summary-nav", "summary-nav-growth")
navigator("growth", "growth-nav-summary", "growth-nav-growth")

# page.json of Summary: drop interaction entries for the removed button
pj = R / "summary" / "page.json"
d = load(pj)


def strip(o):
    if isinstance(o, dict):
        return {k: strip(v) for k, v in o.items()}
    if isinstance(o, list):
        return [strip(x) for x in o if not (isinstance(x, dict) and x.get("target") == "summary-nav-growth")]
    return o


save(pj, strip(d))
print("ok")
