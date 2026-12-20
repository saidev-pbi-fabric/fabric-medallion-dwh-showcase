"""
33_make_record_B8_WRITE.py: write the layer record for build 8 (Power BI page 1 "Summary" to design v2).

What it does (WRITE: creates docs/report-build/layers/B8_v2-summary.json): the allowed paths, the rule quotes
  (copied from the records of builds 4, 5 and 7 so each quote is known to be in its skill file) and the lookup
  commands for every visual type on the page. Then checks that every quote is found in its skill file.
Prerequisites: Python 3.10+; the Microsoft and Data Goblin skill folders under ~/.claude; records B4, B5, B7 exist.
Run: python scripts/06_report/33_make_record_B8_WRITE.py
Expected: "wrote <path>: N rules, M lookups" and "all quotes found". Exit 0.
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
OUT = LAYERS / "B8_v2-summary.json"
SEEN, RULES = set(), []
for name in ["B4_layout-cards", "B5_sparklines", "B7_label-contrast"]:
    for r in json.loads((LAYERS / f"{name}.json").read_text(encoding="utf-8"))["rules"]:
        key = (r["source"], r["file"], r["quote"])
        if key not in SEEN:
            SEEN.add(key); RULES.append({"visual": "summary/*", "source": r["source"], "file": r["file"], "quote": r["quote"]})
TYPES = ["cardVisual", "areaChart", "lineChart", "hundredPercentStackedColumnChart", "textbox", "actionButton", "slicer"]
LOOKUPS = [{"visual": "summary/*", "command": f"powerbi-report-author formatting list-objects {t}", "out": f"B8_v2-summary/lookup-{i:02d}.json"}
           for i, t in enumerate(TYPES, 1)]


def norm(t):
    return re.sub(r"\s+", " ", t).strip()


bad = 0
for r in RULES:
    if norm(r["quote"]) not in norm((ROOTS[r["source"]] / r["file"]).read_text(encoding="utf-8", errors="replace")):
        print("MISSING quote:", r["file"], r["quote"][:60]); bad += 1
record = {
    "layer": "B8_v2-summary",
    "report_dir": "../../../fabric/rpt_sales_review.Report",
    "fix_rounds": 0,
    "allowed_paths": ["definition/pages/summary/*", "definition/pages/summary/visuals/*", "definition/pages/pages.json",
                      "definition/report.json", "StaticResources/RegisteredResources/*"],
    "rules": RULES,
    "lookups": LOOKUPS,
    "validation": {"file_hashes": {}},
}
OUT.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
print(f"wrote {OUT}: {len(RULES)} rules, {len(LOOKUPS)} lookups")
print("all quotes found" if not bad else f"{bad} quote(s) missing")
sys.exit(1 if bad else 0)
