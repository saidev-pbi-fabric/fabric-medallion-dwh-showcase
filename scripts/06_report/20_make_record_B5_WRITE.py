"""
20_make_record_B5_WRITE.py: write the layer record for build 5 (sparklines, card height, bar width, layout).

What it does (WRITE: creates docs/report-build/layers/B5_sparklines.json): builds the record from a short table
  of visuals, their rule quotes and lookup commands, then checks that every quote is found in its skill file.
  The page file is allowed too (to turn off cross-filtering from the sparklines).
Prerequisites: Python 3.10+; the Microsoft and Data Goblin skill folders under ~/.claude.
Run: python scripts/06_report/20_make_record_B5_WRITE.py
Expected: "wrote <path>: N visuals, M rules, K lookups" and "all quotes found". Exit 0.
"""
import json
import pathlib
import re
import sys

HOME = pathlib.Path.home()
ROOTS = {"msft": HOME / ".claude/skills-for-fabric/plugins/powerbi-authoring/skills/powerbi-report-cli",
         "goblin": HOME / ".claude/plugins/marketplaces/power-bi-agentic-development/plugins/reports/skills"}
OUT = pathlib.Path(__file__).resolve().parents[2] / "docs/report-build/layers/B5_sparklines.json"

CARD_M = ("references/authoring/card-part-02.md", "Card Sizing (Required)")
CARD_G = ("pbi-report-design/references/cards-and-kpis.md",
          "Comparative metrics (orders vs. prior year) outperform absolute ones because they immediately signal relative performance.")
SPK_M = ("references/authoring/cartesian-part-02.md", "Visual types with `lineStyles`:** areaChart")
SPK_G = ("pbi-report-design/references/cards-and-kpis.md", "A sparkline showing performance against target reveals directional movement.")
COL_M = ("references/authoring/cartesian-part-02.md", "layout — Gap & Series Order")
COL_G = ("pbi-report-design/references/chart-selection.md", "Labels earn their place only when the exact value matters and cannot be read off the axis")
MTX_M = ("references/authoring/conditional-formatting.md", "Input must be numeric; gradient stops must provide valid colors.")
MTX_G = ("pbi-report-design/references/tables-and-matrices.md", "Remove banded row shading (or use an extremely subtle tint, 2-3% opacity)")
TXT_M = ("references/authoring/textbox.md", "For static text, `textRuns[].value` is a plain string.")
TXT_G = ("pbi-report-design/references/layout-guidelines.md", "Consistent spacing:** Equal gaps between all visuals")

V = {}
for n in ("p1-sales-card", "p1-orders-card", "p1-buyers-card", "p1-sales-per-order-card"):
    V[n] = (CARD_M, CARD_G, "formatting list-objects cardVisual")
for n in ("p1-sales-spark", "p1-orders-spark", "p1-buyers-spark", "p1-sales-per-order-spark"):
    V[n] = (SPK_M, SPK_G, "formatting list-objects areaChart")
V["p1-sales-by-month-and-year"] = (MTX_M, MTX_G, "formatting list-objects pivotTable")
V["p1-basket-orders-by-year-and-basket-type"] = (COL_M, COL_G, "formatting list-objects hundredPercentStackedColumnChart")
for n in ("p1-what-changed", "p1-what-changed-2", "p1-what-changed-3", "p1-what-changed-4"):
    V[n] = (TXT_M, TXT_G, "formatting list-objects textbox")


def norm(t: str) -> str:
    return re.sub(r"\s+", " ", t).strip()


rules, lookups, bad = [], [], 0
for i, (vid, (m, g, cmd)) in enumerate(V.items(), 1):
    key = f"summary/{vid}"
    for src, (f, q) in (("msft", m), ("goblin", g)):
        rules.append({"visual": key, "source": src, "file": f, "quote": q})
        if norm(q) not in norm((ROOTS[src] / f).read_text(encoding="utf-8")):
            print("MISSING quote:", f, q[:60]); bad += 1
    lookups.append({"visual": key, "command": f"powerbi-report-author {cmd}", "out": f"B5_sparklines/lookup-{i:02d}.json"})

record = {
    "layer": "B5_sparklines",
    "report_dir": "../../../fabric/rpt_sales_review.Report",
    "fix_rounds": 0,
    "allowed_paths": [f"definition/pages/summary/visuals/{v}/*" for v in V] + ["definition/pages/summary/page.json"],
    "rules": rules,
    "lookups": lookups,
    "validation": {"file_hashes": {}},
}
OUT.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
print(f"wrote {OUT}: {len(V)} visuals, {len(rules)} rules, {len(lookups)} lookups")
print("all quotes found" if not bad else f"{bad} quote(s) missing")
sys.exit(1 if bad else 0)
