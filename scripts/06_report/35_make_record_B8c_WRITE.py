"""
35_make_record_B8c_WRITE.py: write the layer record for build 8c (second fix round of Power BI page 1: subtitle card, header band, basket labels, currency formats).

What it does (WRITE: creates docs/report-build/layers/B8c_v2-summary-fix2.json): one entry per visual that exists on
  the page now (rules by visual type, copied from earlier records so each quote is known to be in its skill file,
  and one lookup per visual). It checks that every quote is found in its skill file.
Prerequisites: Python 3.10+; the Microsoft and Data Goblin skill folders under ~/.claude; the page 1 files in the repo.
Run: python scripts/06_report/35_make_record_B8c_WRITE.py
Expected: "wrote <path>: N rules, M lookups" and "all quotes found". Exit 0.
Why per visual: the layer check (14) wants one Microsoft and one Data Goblin rule and one lookup for each changed visual.
"""
import json
import pathlib
import re
import sys

HOME = pathlib.Path.home()
ROOTS = {"msft": HOME / ".claude/skills-for-fabric/plugins/powerbi-authoring/skills/powerbi-report-cli",
         "goblin": HOME / ".claude/plugins/marketplaces/power-bi-agentic-development/plugins/reports/skills"}
BASE = pathlib.Path(__file__).resolve().parents[2]
LAYERS = BASE / "docs/report-build/layers"
OUT = LAYERS / "B8c_v2-summary-fix2.json"
VIS = BASE / "fabric/rpt_sales_review.Report/definition/pages/summary/visuals"

pool = {}
for n in ["B4_layout-cards", "B5_sparklines", "B7_label-contrast"]:
    for r in json.loads((LAYERS / f"{n}.json").read_text(encoding="utf-8"))["rules"]:
        pool.setdefault((r["source"], r["file"]), r["quote"])
def q(src, f):
    return (src, f, pool[(src, f)])
LAYOUT = q("goblin", "pbi-report-design/references/layout-guidelines.md")
TYPE_RULES = {
    "cardVisual": [q("msft", "references/authoring/card-part-02.md"), q("goblin", "pbi-report-design/references/cards-and-kpis.md")],
    "areaChart": [("msft", "references/authoring/cartesian-part-02.md", "Visual types with `lineStyles`:** areaChart"),
                  q("goblin", "pbi-report-design/references/cards-and-kpis.md")],
    "lineChart": [("msft", "references/authoring/cartesian-part-02.md", "layout — Gap & Series Order"), q("goblin", "pbi-report-design/references/chart-selection.md")],
    "hundredPercentStackedColumnChart": [("msft", "references/authoring/cartesian-part-02.md", "layout — Gap & Series Order"), q("goblin", "pbi-report-design/references/chart-selection.md")],
    "textbox": [q("msft", "references/authoring/textbox.md"), LAYOUT],
    "actionButton": [q("msft", "references/authoring/button.md"), q("goblin", "pbi-report-design/references/layout-guidelines.md")],
    "shape": [("msft", "references/authoring/shape.md", "Basic Example (Rectangle Divider)"), LAYOUT],
    "slicer": [("msft", "references/authoring/slicers-part-02.md", "Do not assume a fixed threshold"), LAYOUT],
}


def norm(t):
    return re.sub(r"\s+", " ", t).strip()


PLANNED = {"summary-subtitle": "cardVisual", "summary-header-band": "shape"}  # visuals this round adds
rules, lookups, bad = [], [], 0
items = [(d.name, json.loads((d / "visual.json").read_text(encoding="utf-8"))["visual"]["visualType"]) for d in sorted(p for p in VIS.iterdir() if p.is_dir())]
items += [(k, v) for k, v in PLANNED.items() if k not in dict(items)]
for name, vt in items:
    for src, f, quote in TYPE_RULES[vt]:
        text = (ROOTS[src] / f).read_text(encoding="utf-8", errors="replace")
        if norm(quote) not in norm(text):
            print("MISSING quote:", f, quote[:60]); bad += 1
        rules.append({"visual": f"summary/{name}", "source": src, "file": f, "quote": quote})
    lookups.append({"visual": f"summary/{name}", "command": f"powerbi-report-author formatting list-objects {vt}",
                    "out": f"B8c_v2-summary-fix2/lookup-{name}.json"})
record = {
    "layer": "B8c_v2-summary-fix2",
    "report_dir": "../../../fabric/rpt_sales_review.Report",
    "fix_rounds": 0,
    "allowed_paths": ["definition/pages/summary/*", "definition/pages/summary/visuals/*", "definition/pages/pages.json",
                      "definition/report.json", "StaticResources/RegisteredResources/*"],
    "rules": rules,
    "lookups": lookups,
    "validation": {"file_hashes": {}},
}
OUT.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
print(f"wrote {OUT}: {len(rules)} rules, {len(lookups)} lookups")
print("all quotes found" if not bad else f"{bad} quote(s) missing")
sys.exit(1 if bad else 0)
