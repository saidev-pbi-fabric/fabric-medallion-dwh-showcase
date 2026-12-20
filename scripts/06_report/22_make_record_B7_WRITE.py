"""
22_make_record_B7_WRITE.py: write the layer record for build 7 (label contrast on the basket chart, lesson L24).

What it does (WRITE: creates docs/report-build/layers/B7_label-contrast.json): one visual, its rule quotes and
  its lookup commands, then checks that every quote is found in its skill file.
Prerequisites: Python 3.10+; the Microsoft and Data Goblin skill folders under ~/.claude.
Run: python scripts/06_report/22_make_record_B7_WRITE.py
Expected: "wrote <path>: 1 visuals, 2 rules, 2 lookups" and "all quotes found". Exit 0.
"""
import json
import pathlib
import re
import sys

HOME = pathlib.Path.home()
ROOTS = {"msft": HOME / ".claude/skills-for-fabric/plugins/powerbi-authoring/skills/powerbi-report-cli",
         "goblin": HOME / ".claude/plugins/marketplaces/power-bi-agentic-development/plugins/reports/skills"}
OUT = pathlib.Path(__file__).resolve().parents[2] / "docs/report-build/layers/B7_label-contrast.json"
VID = "p1-basket-orders-by-year-and-basket-type"
RULES = [("msft", "references/authoring/cartesian-part-02.md", "layout — Gap & Series Order"),
         ("goblin", "pbi-report-design/references/chart-selection.md",
          "Labels earn their place only when the exact value matters and cannot be read off the axis")]
LOOKUPS = ["formatting list-objects hundredPercentStackedColumnChart", "formatting describe-object hundredPercentStackedColumnChart labels"]


def norm(t: str) -> str:
    return re.sub(r"\s+", " ", t).strip()


bad = 0
for src, f, q in RULES:
    if norm(q) not in norm((ROOTS[src] / f).read_text(encoding="utf-8")):
        print("MISSING quote:", f, q[:60]); bad += 1
record = {
    "layer": "B7_label-contrast",
    "report_dir": "../../../fabric/rpt_sales_review.Report",
    "fix_rounds": 0,
    "allowed_paths": [f"definition/pages/summary/visuals/{VID}/*"],
    "rules": [{"visual": f"summary/{VID}", "source": s, "file": f, "quote": q} for s, f, q in RULES],
    "lookups": [{"visual": f"summary/{VID}", "command": f"powerbi-report-author {c}", "out": f"B7_label-contrast/lookup-{i:02d}.json"}
                for i, c in enumerate(LOOKUPS, 1)],
    "validation": {"file_hashes": {}},
}
OUT.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
print(f"wrote {OUT}: 1 visuals, {len(RULES)} rules, {len(LOOKUPS)} lookups")
print("all quotes found" if not bad else f"{bad} quote(s) missing")
sys.exit(1 if bad else 0)
