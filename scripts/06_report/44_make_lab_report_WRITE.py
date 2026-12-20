"""
44_make_lab_report_WRITE.py
What:     Builds a scratch report folder (scratch/lab2/rpt_lab.Report) with ONE page "lab" that holds many
          design variants side by side: card heights, slicer heights, chart padding. It clones visuals
          from the real report. WRITE: only writes inside scratch/lab. Publishing is a separate step (script 10).
Needs:    fabric/rpt_sales_review.Report in the repo. Python 3 standard library.
Run:      python scripts/06_report/44_make_lab_report_WRITE.py
Expected: "lab report written" and the list of variants.
"""
import json, pathlib, shutil, copy

SRC = pathlib.Path("fabric/rpt_sales_review.Report")
DST = pathlib.Path("scratch/lab2/rpt_lab.Report")   # a fresh folder each run; OneDrive blocks deleting folders in scratch
shutil.copytree(SRC, DST, ignore=shutil.ignore_patterns("pages"))
pages = DST / "definition/pages"
pages.mkdir(parents=True, exist_ok=True)
page = pages / "lab"; (page / "visuals").mkdir(parents=True)
(pages / "pages.json").write_text(json.dumps({"$schema": json.load(open(SRC / "definition/pages/pages.json"))["$schema"],
                                              "pageOrder": ["lab"], "activePageName": "lab"}, indent=2), encoding="utf-8")
base_page = json.loads((SRC / "definition/pages/summary/page.json").read_text(encoding="utf-8"))
base_page.update(name="lab", displayName="Lab", height=700, width=1120)
base_page.pop("visualInteractions", None)
base_page["objects"]["background"][0]["properties"]["color"]["solid"]["color"]["expr"]["Literal"]["Value"] = "'#f7f7f8'"
(page / "page.json").write_text(json.dumps(base_page, indent=2), encoding="utf-8")

def load(pg, v): return json.loads((SRC / f"definition/pages/{pg}/visuals/{v}/visual.json").read_text(encoding="utf-8"))
def lit(x): return {"expr": {"Literal": {"Value": x}}}
def put(name, d, x, y, w, h):
    d = copy.deepcopy(d); d["name"] = name
    d["position"].update(x=x, y=y, width=w, height=h)
    d.pop("filterConfig", None) if False else None
    (page / "visuals" / name).mkdir(); (page / "visuals" / name / "visual.json").write_text(json.dumps(d, indent=2), encoding="utf-8")

variants = []
# Row 1: card heights x top padding (label at 9 pt, value 22 pt)
card = load("summary", "summary-sales")
for i, (h, pad, sp) in enumerate([(104, 10, 3), (120, 10, 3), (120, 14, 2), (136, 12, 4)]):
    d = copy.deepcopy(card)
    d["visual"]["visualContainerObjects"]["padding"][0]["properties"]["top"] = lit(f"{pad}D")
    d["visual"]["objects"]["spacing"][0]["properties"]["verticalSpacing"] = lit(f"{sp}D")
    put(f"card-h{h}-pad{pad}-sp{sp}", d, 16 + i * 276, 16, 260, h); variants.append(f"card h{h} pad{pad} spacing{sp}")
# Row 2: slicer heights
sl = load("summary", "p1-year-slicer")
for i, h in enumerate([48, 56, 64, 72]):
    put(f"slicer-h{h}", sl, 16 + i * 140, 170 + 0, 116, h); variants.append(f"slicer h{h}")
# Row 3: basket chart, container padding and legend position
ch = load("summary", "summary-basket")
for i, (pad, leg) in enumerate([(8, "TopRight"), (12, "TopRight"), (16, "TopRight")]):
    d = copy.deepcopy(ch)
    pp = d["visual"]["visualContainerObjects"]["padding"][0]["properties"]
    for k in ("left", "right"): pp[k] = lit(f"{pad}D")
    pp["top"] = lit(f"{pad}D"); pp["bottom"] = lit(f"{pad}D")
    d["visual"]["objects"]["legend"][0]["properties"]["position"] = lit(f"'{leg}'")
    put(f"chart-pad{pad}-legend{leg}", d, 16 + i * 372, 260, 356, 330); variants.append(f"chart pad{pad} legend {leg}")
print("lab report written:", len(variants), "variants:", "; ".join(variants))
