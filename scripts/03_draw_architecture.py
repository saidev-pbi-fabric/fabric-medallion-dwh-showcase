"""
What:          Writes the Phase 1 architecture diagram as an Excalidraw file (docs/diagrams/architecture.excalidraw).
Prerequisites: Python 3.10+, standard library only.
How to run:    python scripts/03_draw_architecture.py
Expected:      Prints "wrote ...architecture.excalidraw". Open the file at excalidraw.com (File > Open) or in the
               VS Code Excalidraw extension, then export SVG/PNG to docs/diagrams/.
Source:        PLAN.md section 7 (Q1 to Q6) and docs/execution-plan.md.
"""
import json
import random
from pathlib import Path

OUT = Path(__file__).resolve().parents[1] / "docs" / "diagrams" / "architecture.excalidraw"
random.seed(7)
elements = []

COLORS = {
    "source": "#e9ecef", "pipeline": "#d0bfff", "landing": "#a5d8ff",
    "bronze": "#ffd8a8", "silver": "#dee2e6", "gold": "#ffec99",
    "audit": "#b2f2bb", "alert": "#ffc9c9", "frame": "transparent",
}


def base(kind, x, y, w, h, **extra):
    e = {
        "id": f"{kind}_{len(elements)}", "type": kind, "x": x, "y": y, "width": w, "height": h,
        "angle": 0, "strokeColor": "#1e1e1e", "backgroundColor": "transparent", "fillStyle": "solid",
        "strokeWidth": 2, "strokeStyle": "solid", "roughness": 1, "opacity": 100, "groupIds": [],
        "frameId": None, "roundness": None, "seed": random.randint(1, 2**31), "version": 1,
        "versionNonce": random.randint(1, 2**31), "isDeleted": False, "boundElements": [],
        "updated": 1, "link": None, "locked": False,
    }
    e.update(extra)
    elements.append(e)
    return e


def text(x, y, w, h, s, size=20, container=None, align="center"):
    return base("text", x, y, w, h, text=s, originalText=s, fontSize=size, fontFamily=5,
                textAlign=align, verticalAlign="middle", containerId=container, lineHeight=1.25,
                autoResize=True)


def box(x, y, w, h, label, color, dashed=False):
    r = base("rectangle", x, y, w, h, backgroundColor=COLORS[color], roundness={"type": 3},
             strokeStyle="dashed" if dashed else "solid")
    t = text(x + 5, y + 5, w - 10, h - 10, label, container=r["id"])
    r["boundElements"].append({"type": "text", "id": t["id"]})
    return r


def arrow(a, b, label=None, dashed=False, down=False):
    if down:
        x1, y1 = a["x"] + a["width"] / 2, a["y"] + a["height"]
        x2, y2 = b["x"] + b["width"] / 2, b["y"]
    else:
        x1, y1 = a["x"] + a["width"], a["y"] + a["height"] / 2
        x2, y2 = b["x"], b["y"] + b["height"] / 2
    ar = base("arrow", x1, y1, x2 - x1, y2 - y1, points=[[0, 0], [x2 - x1, y2 - y1]],
              lastCommittedPoint=None, startArrowhead=None, endArrowhead="arrow",
              strokeStyle="dashed" if dashed else "solid", roundness={"type": 2},
              startBinding={"elementId": a["id"], "focus": 0, "gap": 4},
              endBinding={"elementId": b["id"], "focus": 0, "gap": 4})
    a["boundElements"].append({"type": "arrow", "id": ar["id"]})
    b["boundElements"].append({"type": "arrow", "id": ar["id"]})
    if label:
        text(min(x1, x2) + abs(x2 - x1) / 2 - 70, min(y1, y2) + abs(y2 - y1) / 2 - 14, 140, 28, label, size=14)
    return ar


# Title
text(40, 20, 1500, 40, "Phase 1 architecture: course data warehouse rebuilt in Microsoft Fabric (full load)", 28, align="left")

# Fabric workspace frame (drawn first so it sits behind)
base("rectangle", 300, 90, 1500, 520, strokeStyle="dashed", strokeWidth=1)
text(320, 100, 400, 30, "Fabric workspace (one workspace, decision Q5)", 16, align="left")

W, H, Y = 200, 110, 200
src = box(40, Y, W, H, "Course GitHub repo\n6 CSV files\n(3 CRM, 3 ERP)", "source")
pl = box(330, Y, W, H, "Pipeline\nCopy activity", "pipeline")
land = box(590, Y, W, H, "Landing Lakehouse\nFiles/landing/\n<source>/<date>/", "landing")
brz = box(850, Y, W, H, "Bronze\nraw tables\nCOPY INTO", "bronze")
slv = box(1110, Y, W, H, "Silver\ncleaned tables\n(course rules)", "silver")
gld = box(1370, Y, W, H, "Gold\nstar schema tables\ndim_customers\ndim_products, fact_sales", "gold")
text(850, 150, 720, 30, "Warehouse wh_dwh_medallion (schemas bronze, silver, gold, audit)", 16, align="left")

arrow(src, pl, "HTTP")
arrow(pl, land, "copy")
arrow(land, brz, "load_bronze")
arrow(brz, slv, "load_silver")
arrow(slv, gld, "load_gold")

# Checks and audit
YC = 400
cb = box(850, YC, W, 80, "Bronze checks\nwarning: log only", "bronze", dashed=True)
cs = box(1110, YC, W, 80, "Silver checks\nstop on failure", "silver", dashed=True)
cg = box(1370, YC, W, 80, "Gold checks\nstop on failure", "gold", dashed=True)
arrow(brz, cb, dashed=True, down=True)
arrow(slv, cs, dashed=True, down=True)
arrow(gld, cg, dashed=True, down=True)
aud = box(1110, 520, 460, 70, "audit.dq_results (every check result)", "audit")
alert = box(1640, 400, 140, 80, "Pass / fail\nalert", "alert")
arrow(cg, alert, "pass or fail")
for c in (cb, cs, cg):
    arrow(c, aud, dashed=True, down=True)
text(40, 640, 1700, 30,
     "Run order (decision Q6): copy > bronze > bronze checks (log only) > silver > silver checks > gold > gold checks > alert.",
     16, align="left")
text(40, 670, 1700, 30,
     "Any failed step (copy, a load, or a stopping check) ends the run and sends the fail alert. "
     "The pass alert goes out only after the gold checks pass.", 16, align="left")

doc = {"type": "excalidraw", "version": 2, "source": "https://excalidraw.com",
       "elements": elements, "appState": {"viewBackgroundColor": "#ffffff", "gridSize": None}, "files": {}}
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(doc, indent=1), encoding="utf-8")
print(f"wrote {OUT}")
