"""
05_redraw_shapes_WRITE.py
What:     Redraws two hand-drawn shapes in docs/mockups/sales_review_mockup.html from live
          model values:
            1. Page 3 Pareto curve: cumulative sales share at buyer rank 1% and every 5% from
               5% to 100% (measure [Cumulative Sales Share by Buyer Rank]). Also the 20% marker
               and the "Top 1%" label.
            2. Page 2 bubble chart: the two average lines (mean of the six plotted countries)
               and their labels, which said "from model".
          WRITE: edits the mock-up in place (git tracks it). It only reads the model. Safe to run
          twice: it rebuilds the same elements from the same live values.
Needs:    Azure CLI signed in; Python 3 standard library; 02_check_mockup_numbers_readonly.py
          in the same folder (reused for the model query).
Run:      python scripts/06_report/05_redraw_shapes_WRITE.py
Expected: prints the Pareto points drawn, the two averages, and "mock-up updated".
"""
import importlib
import pathlib
import re
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(pathlib.Path(__file__).parent))
chk = importlib.import_module("02_check_mockup_numbers_readonly")

HTML = pathlib.Path("docs/mockups/sales_review_mockup.html")
# Pareto plot area, from the mock-up svg: x 0% at 46 and 100% at 372, y 0% at 200 and 100% at 14.
PX0, PX1, PY0, PY1 = 46.0, 372.0, 200.0, 14.0
# Bubble plot area: x 0 at 64 and 8,000 at 614; y 600 at 290 and 1,400 at 14.
BX0, BX1, BXMAX = 64.0, 614.0, 8000.0
BY0, BY1, BYMIN, BYMAX = 290.0, 14.0, 600.0, 1400.0


def px(p):
    return PX0 + (PX1 - PX0) * p / 100.0


def py(share):
    return PY0 - (PY0 - PY1) * share


def main():
    tok = chk.token()
    html = HTML.read_text(encoding="utf-8")

    # ---- Pareto ----
    pcts = [1] + list(range(5, 101, 5))
    rows = chk.run("EVALUATE SUMMARIZECOLUMNS('Buyer Rank'[Buyer Rank Percent], "
                   "FILTER(VALUES('Buyer Rank'[Buyer Rank Percent]), 'Buyer Rank'[Buyer Rank Percent] IN {"
                   + ",".join(str(p) for p in pcts) + '}), "v", [Cumulative Sales Share by Buyer Rank])', tok)
    pts = {int(chk.val(r, "Buyer Rank Percent")): chk.val(r, "v") for r in rows}
    missing = [p for p in pcts if p not in pts or pts[p] is None]
    if missing:
        sys.exit(f"STOP: no live value for buyer rank percent {missing}")
    line = [(0.0, 0.0)] + [(float(p), pts[p]) for p in pcts]
    d = "M" + " L".join(f"{px(p):.1f},{py(s):.1f}" for p, s in line)
    seg = (f'<path d="{d}" fill="none" stroke="#4c6ee6" stroke-width="2.4"/>'
           f'<line x1="{px(20):.1f}" y1="{py(pts[20]):.1f}" x2="{px(20):.1f}" y2="{PY0:.1f}" stroke="#d94f30" stroke-width="1.2" stroke-dasharray="4 3"/>'
           f'<line x1="{PX0:.1f}" y1="{py(pts[20]):.1f}" x2="{px(20):.1f}" y2="{py(pts[20]):.1f}" stroke="#d94f30" stroke-width="1.2" stroke-dasharray="4 3"/>'
           f'<circle cx="{px(20):.1f}" cy="{py(pts[20]):.1f}" r="5" fill="#d94f30"/>'
           f'<text x="{px(20) + 10:.1f}" y="{py(pts[20]) + 18:.1f}" font-size="11" text-anchor="start" fill="#d94f30" font-weight="700" >20% of buyers = {pts[20] * 100:.1f}% of sales</text>'
           f'<circle cx="{px(1):.1f}" cy="{py(pts[1]):.1f}" r="3.5" fill="#4c6ee6"/>'
           f'<text x="{px(1) + 10:.1f}" y="{py(pts[1]) - 6:.1f}" font-size="11" text-anchor="start" fill="#212121" font-weight="400" >Top 1% = {pts[1] * 100:.1f}%</text>')
    k = html.index("Sales Share by Buyer Rank (Pareto)")
    s0 = html.index("<svg", k)
    s1 = html.index("</svg>", s0)
    svg = html[s0:s1]
    a = svg.index('<path d="M46.0,200.0')
    b = svg.index('<line x1="46.0" y1="200.0" x2="372.0" y2="200.0" stroke="#75758a"')
    html = html[:s0] + svg[:a] + seg + svg[b:] + html[s1:]

    # ---- bubble average lines ----
    cr = chk.run("EVALUATE SUMMARIZECOLUMNS(Customer[Country], \"b\", CALCULATE([Buyers], 'Date'[Year] = 2013), "
                 "\"p\", CALCULATE([Sales per Buyer], 'Date'[Year] = 2013))", tok)
    plotted = ["United States", "Australia", "United Kingdom", "Germany", "France", "Canada"]
    cr = [r for r in cr if chk.val(r, "Country") in plotted]
    if len(cr) != 6 or any(chk.val(r, "b") is None or chk.val(r, "p") is None for r in cr):
        sys.exit("STOP: need a live value for each of the six plotted countries")
    avg_b = round(sum(chk.val(r, "b") for r in cr) / len(cr))
    avg_p = round(sum(chk.val(r, "p") for r in cr) / len(cr))
    xb = BX0 + (BX1 - BX0) * avg_b / BXMAX
    yp = BY0 - (BY0 - BY1) * (avg_p - BYMIN) / (BYMAX - BYMIN)
    k = html.index("Markets 2013: Buyers")
    s0 = html.index("<svg", k)
    s1 = html.index("</svg>", s0)
    svg = html[s0:s1]
    dashed = list(re.finditer(r'<line x1="([\d.]+)" y1="([\d.]+)" x2="([\d.]+)" y2="([\d.]+)" stroke="#75758a" stroke-width="1.3" stroke-dasharray="5 3"/>', svg))
    if len(dashed) != 2:
        sys.exit(f"STOP: expected 2 dashed average lines, found {len(dashed)}")
    v, h = dashed[0], dashed[1]
    svg = (svg[:v.start()] + f'<line x1="{xb:.1f}" y1="{BY1:.1f}" x2="{xb:.1f}" y2="{BY0:.1f}" stroke="#75758a" stroke-width="1.3" stroke-dasharray="5 3"/>'
           + svg[v.end():h.start()] + f'<line x1="{BX0:.1f}" y1="{yp:.1f}" x2="{BX1:.1f}" y2="{yp:.1f}" stroke="#75758a" stroke-width="1.3" stroke-dasharray="5 3"/>' + svg[h.end():])
    svg = re.sub(r'<text x="[\d.]+" y="25.0" font-size="11" text-anchor="start" fill="#75758a" font-weight="400" >Average Buyers[^<]*</text>',
                 f'<text x="{xb + 5:.1f}" y="25.0" font-size="11" text-anchor="start" fill="#75758a" font-weight="400" >Average Buyers: {avg_b:,}</text>', svg)
    svg = re.sub(r'<text x="612.0" y="[\d.]+" font-size="11" text-anchor="end" fill="#75758a" font-weight="400" >Average Sales per Buyer[^<]*</text>',
                 f'<text x="612.0" y="{yp - 5:.1f}" font-size="11" text-anchor="end" fill="#75758a" font-weight="400" >Average Sales per Buyer: {avg_p:,}</text>', svg)
    html = html[:s0] + svg + html[s1:]

    html = html.replace('<div class="fmtag top">Curve shape: from model</div>', "")
    HTML.write_text(html, encoding="utf-8")
    print("Pareto points drawn:", {p: round(pts[p], 4) for p in (1, 5, 10, 20, 50, 100)}, "... (22 points incl. origin)")
    print(f"bubble averages: buyers {avg_b:,} (x {xb:.1f}), sales per buyer {avg_p:,} (y {yp:.1f})")
    print("mock-up updated")


if __name__ == "__main__":
    main()
