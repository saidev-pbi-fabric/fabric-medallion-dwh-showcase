"""
06_apply_look_decisions_WRITE.py
What:     Applies three look-and-feel decisions (Saidev, 2026-12-11) to
          docs/mockups/sales_review_mockup.html:
            1. Page navigator (3 buttons) in the header of pages 1 to 3, with a spec row for each.
            2. Segoe UI for headings and body text (was Space Grotesk and Inter).
            3. No tooltip page: the bubble chart spec uses the standard tooltip.
          WRITE: edits the mock-up in place (git tracks it). No model calls. Safe to run twice:
          every change checks first whether it is already there.
Needs:    Python 3 standard library.
Run:      python scripts/06_report/06_apply_look_decisions_WRITE.py
Expected: prints one line per change: "done" or "already there".
"""
import pathlib
import re

HTML = pathlib.Path("docs/mockups/sales_review_mockup.html")
t = HTML.read_text(encoding="utf-8")


def say(msg, changed):
    print(("done: " if changed else "already there: ") + msg)


# 2. fonts
t_start = t
old_f = "'Space Grotesk','Segoe UI',-apple-system,Roboto,sans-serif"
new_f = "'Segoe UI',-apple-system,Roboto,sans-serif"
t = t.replace(old_f, new_f)
t = t.replace("--bf:'Inter','Segoe UI',-apple-system,Roboto,sans-serif", "--bf:" + new_f)
say("fonts set to Segoe UI", t != t_start)

# 1. navigator: css, header buttons on pages 1 to 3, spec rows
css = (".nav{position:absolute;top:10px;left:640px;height:32px;display:flex;gap:6px}"
       ".nb{width:88px;height:32px;display:flex;align-items:center;justify-content:center;border:1px solid #75758a;"
       "border-radius:4px;background:#fff;font-size:12px;font-weight:600;color:var(--primary)}"
       ".nb.on{background:var(--primary);color:#fff;border-color:var(--primary)}")
if ".nav{" not in t:
    t = t.replace("</style>", css + "</style>", 1)
    say("navigator css", True)
else:
    say("navigator css", False)

names = ["Summary", "Growth", "Customers"]
parts = t.split('<div class="canvas" style="width:1280px;height:720px"><div class="tb">')
if len(parts) != 5:
    raise SystemExit(f"STOP: expected 4 canvases, found {len(parts) - 1}")
out = parts[0]
added = 0
for i, body in enumerate(parts[1:], 1):
    if i <= 3 and 'class="nav"' not in body.split("</div></div>", 1)[0] + body[:2500]:
        nav = '<div class="nav">' + "".join(f'<span class="nb{" on" if n == i - 1 else ""}">{nm}</span>' for n, nm in enumerate(names)) + "</div>"
        body = nav + body
        added += 1
    out += '<div class="canvas" style="width:1280px;height:720px"><div class="tb">' + body
t = out
say(f"navigator buttons on pages 1 to 3 ({added} added)", added > 0)

spec_row = ("<tr><td>Page navigator</td><td>Page navigator (3 buttons)</td>"
            "<td>None. Buttons for Summary, Growth and Customers. Page 4 is hidden and has its own Back button.</td>"
            "<td>None</td><td>Click a button to open that page. The button of the current page is filled dark.</td><td>All</td></tr>")
tables = [m.start() for m in re.finditer(r'<table class="spec">', t)]
added = 0
for pos in reversed(tables[:3]):
    tb = t.index("<tbody>", pos) + len("<tbody>")
    if t[tb:tb + 40].startswith("<tr><td>Page navigator"):
        continue
    t = t[:tb] + spec_row + t[tb:]
    added += 1
say(f"navigator spec rows ({added} added)", added > 0)

# 3. tooltip
old_tt = "Tooltip: report page (320 x 240, hidden) with Sales, Buyers, Sales per Buyer and Sales YoY % for the hovered Customer[Country];"
new_tt = "Tooltip: the standard tooltip, with Sales, Buyers, Sales per Buyer and Sales YoY % added as tooltip fields for the hovered Customer[Country];"
say("tooltip page dropped from the spec", old_tt in t)
t = t.replace(old_tt, new_tt)

HTML.write_text(t, encoding="utf-8")
