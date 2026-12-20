"""
19_make_record_B4_WRITE.py: write the layer record for build 4 (layout, cards with change value, polish).

What it does (WRITE: creates docs/report-build/layers/B4_layout-cards.json): builds the record from a short table of
  visuals, their rule quotes and lookup commands, so that a long record is not typed by hand. It then checks that
  every quote is found in its skill file (same rule as the layer check) and exits 1 if one is missing.
Prerequisites: Python 3.10+; the Microsoft and Data Goblin skill folders under ~/.claude.
Run: python scripts/06_report/19_make_record_B4_WRITE.py
Expected: "wrote <path>: N visuals, M rules, K lookups" and "all quotes found". Exit 0.
"""
import json
import pathlib
import re
import sys

HOME = pathlib.Path.home()
ROOTS = {"msft": HOME / ".claude/skills-for-fabric/plugins/powerbi-authoring/skills/powerbi-report-cli",
         "goblin": HOME / ".claude/plugins/marketplaces/power-bi-agentic-development/plugins/reports/skills"}
OUT = pathlib.Path(__file__).resolve().parents[2] / "docs/report-build/layers/B4_layout-cards.json"

CARD_M = ("references/authoring/card-part-02.md", "Card Sizing (Required)")
CARD_G = ("pbi-report-design/references/cards-and-kpis.md",
          "Comparative metrics (orders vs. prior year) outperform absolute ones because they immediately signal relative performance.")
TXT_M = ("references/authoring/textbox.md", "For static text, `textRuns[].value` is a plain string.")
TXT_G = ("pbi-report-design/references/layout-guidelines.md", "Consistent spacing:** Equal gaps between all visuals")

# visual -> (msft rule, goblin rule, lookup command)
V = {
    "p1-nav-summary": (("references/authoring/button.md", "a button does **not** scroll, shrink-to-fit, or wrap"),
                       ("pbi-report-design/references/layout-guidelines.md", "Use 8px or 16px grid for consistent alignment"),
                       "formatting list-objects actionButton"),
    "p1-sales-card": (CARD_M, CARD_G, "formatting list-objects cardVisual"),
    "p1-orders-card": (CARD_M, CARD_G, "formatting list-objects cardVisual"),
    "p1-buyers-card": (CARD_M, CARD_G, "formatting list-objects cardVisual"),
    "p1-sales-per-order-card": (CARD_M, CARD_G, "formatting list-objects cardVisual"),
    "p1-sales-by-month-and-year": (("references/authoring/conditional-formatting.md", "Input must be numeric; gradient stops must provide valid colors."),
                                   ("pbi-report-design/references/visual-colors.md", "the measure is continuous and comparable across rows"),
                                   "formatting list-objects pivotTable"),
    "p1-basket-orders-by-year-and-basket-type": (("references/authoring/cartesian.md", "`columnChart` | Vertical | Stacked"),
                                                 ("pbi-report-design/references/chart-selection.md", "Labels earn their place only when the exact value matters and cannot be read off the axis"),
                                                 "formatting list-objects hundredPercentStackedColumnChart"),
    "p1-what-changed": (TXT_M, TXT_G, "formatting list-objects textbox"),
    "p1-what-changed-2": (TXT_M, TXT_G, "formatting list-objects textbox"),
    "p1-what-changed-3": (TXT_M, TXT_G, "formatting list-objects textbox"),
    "p1-what-changed-4": (TXT_M, TXT_G, "formatting list-objects textbox"),
}


def norm(t: str) -> str:
    return re.sub(r"\s+", " ", t).strip()


rules, lookups, bad = [], [], 0
for i, (vid, (m, g, cmd)) in enumerate(V.items(), 1):
    key = f"summary/{vid}"
    for src, (f, q) in (("msft", m), ("goblin", g)):
        rules.append({"visual": key, "source": src, "file": f, "quote": q})
        text = (ROOTS[src] / f).read_text(encoding="utf-8")
        if norm(q) not in norm(text):
            print("MISSING quote:", f, q[:60]); bad += 1
    lookups.append({"visual": key, "command": f"powerbi-report-author {cmd}", "out": f"B4_layout-cards/lookup-{i:02d}.json"})

record = {
    "layer": "B4_layout-cards",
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
