"""
21_make_record_B6_WRITE.py: write the layer record for build 6 (safe polish after the cold design reviews).

What it does (WRITE: creates docs/report-build/layers/B6_polish2.json): builds the record from a short table of
  visuals, rule quotes and lookup commands, then checks that every quote is found in its skill file.
Prerequisites: Python 3.10+; the Microsoft and Data Goblin skill folders under ~/.claude.
Run: python scripts/06_report/21_make_record_B6_WRITE.py
Expected: "wrote <path>: N visuals, M rules, K lookups" and "all quotes found". Exit 0.
"""
import json
import pathlib
import re
import sys

HOME = pathlib.Path.home()
ROOTS = {"msft": HOME / ".claude/skills-for-fabric/plugins/powerbi-authoring/skills/powerbi-report-cli",
         "goblin": HOME / ".claude/plugins/marketplaces/power-bi-agentic-development/plugins/reports/skills"}
OUT = pathlib.Path(__file__).resolve().parents[2] / "docs/report-build/layers/B6_polish2.json"

SPK_M = ("references/authoring/cartesian-part-02.md", "Visual types with `lineStyles`:** areaChart")
SPK_G = ("pbi-report-design/references/cards-and-kpis.md", "A sparkline showing performance against target reveals directional movement.")
COL_M = ("references/authoring/cartesian-part-02.md", "layout — Gap & Series Order")
COL_G = ("pbi-report-design/references/chart-selection.md", "Labels earn their place only when the exact value matters and cannot be read off the axis")
TXT_M = ("references/authoring/textbox.md", "For static text, `textRuns[].value` is a plain string.")
TTL_G = ("pbi-report-design/references/page-titles.md", "Clearly describe page purpose, spell out abbreviations")
LAY_G = ("pbi-report-design/references/layout-guidelines.md", "Consistent spacing:** Equal gaps between all visuals")
SLC_M = ("references/authoring/slicers.md", "To make it a dropdown slicer, set it to 'Dropdown'.")

V = {}
for n in ("p1-sales-spark", "p1-orders-spark", "p1-buyers-spark", "p1-sales-per-order-spark"):
    V[n] = (SPK_M, SPK_G, "formatting list-objects areaChart")
V["p1-basket-orders-by-year-and-basket-type"] = (COL_M, COL_G, "formatting list-objects hundredPercentStackedColumnChart")
V["p1-title"] = (TXT_M, TTL_G, "formatting list-objects textbox")
V["p1-subtitle"] = (TXT_M, TTL_G, "formatting list-objects textbox")
V["p1-year-slicer"] = (SLC_M, LAY_G, "formatting list-objects slicer")
V["p1-country-slicer"] = (SLC_M, LAY_G, "formatting list-objects slicer")
V["p1-year-label"] = (TXT_M, LAY_G, "formatting list-objects textbox")
V["p1-country-label"] = (TXT_M, LAY_G, "formatting list-objects textbox")


def norm(t: str) -> str:
    return re.sub(r"\s+", " ", t).strip()


rules, lookups, bad = [], [], 0
for i, (vid, (m, g, cmd)) in enumerate(V.items(), 1):
    key = f"summary/{vid}"
    for src, (f, q) in (("msft", m), ("goblin", g)):
        rules.append({"visual": key, "source": src, "file": f, "quote": q})
        if norm(q) not in norm((ROOTS[src] / f).read_text(encoding="utf-8")):
            print("MISSING quote:", f, q[:60]); bad += 1
    lookups.append({"visual": key, "command": f"powerbi-report-author {cmd}", "out": f"B6_polish2/lookup-{i:02d}.json"})

record = {
    "layer": "B6_polish2",
    "report_dir": "../../../fabric/rpt_sales_review.Report",
    "fix_rounds": 0,
    "allowed_paths": [f"definition/pages/summary/visuals/{v}/*" for v in V],
    "rules": rules,
    "lookups": lookups,
    "validation": {"file_hashes": {}},
}
OUT.write_text(json.dumps(record, indent=2) + "\n", encoding="utf-8")
print(f"wrote {OUT}: {len(V)} visuals, {len(rules)} rules, {len(lookups)} lookups")
print("all quotes found" if not bad else f"{bad} quote(s) missing")
sys.exit(1 if bad else 0)
