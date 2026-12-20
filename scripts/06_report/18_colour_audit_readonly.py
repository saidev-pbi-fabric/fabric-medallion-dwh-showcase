"""
18_colour_audit_readonly.py: compare the colours of the HTML mock-up page with the report files.

What it does (read-only): lists every hex colour used on one HTML page canvas (inline styles, style
  blocks for the canvas classes, SVG fill and stroke) with how often it appears, then every hex colour in
  the report page files (visual.json, page.json) and the registered theme. It prints:
    - colours the HTML uses that the report does not use (missing in the report),
    - colours the report uses that the HTML does not use (extra in the report),
    - the shared colours.
  It compares the colours as design tokens. It does not prove that a colour sits on the right element:
  the screenshot comparison does that.
Prerequisites: Python 3.10+.
Run: python scripts/06_report/18_colour_audit_readonly.py [page number, default 1]
Expected: three lists and a summary line "missing N, extra M, shared K". Exit 0 always (it is a report).
"""
import collections
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
HEX = re.compile(r"#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b")


def norm(h: str) -> str:
    h = h.lower()
    return "#" + "".join(c * 2 for c in h[1:]) if len(h) == 4 else h


def html_colours(page: int) -> collections.Counter:
    html = (ROOT / "docs/mockups/sales_review_mockup.html").read_text(encoding="utf-8")
    m = re.search(rf'<section class="pg" id="p{page}">(.*?)</section>', html, re.S)
    body = m.group(1) if m else ""
    # Canvas class rules from the style block (only rules for classes used in this page).
    css = "".join(re.findall(r"<style>(.*?)</style>", html, re.S))
    used = set(re.findall(r'class="([^"]+)"', body))
    classes = {c for u in used for c in u.split()}
    cnt: collections.Counter = collections.Counter()
    for sel, decl in re.findall(r"([^{}]+)\{([^{}]*)\}", css):
        names = set(re.findall(r"\.([A-Za-z0-9_-]+)", sel))
        if names & classes and not sel.strip().startswith(("html", "body", "h1", "header", ".tabs", ".legend")):
            cnt.update(norm(h) for h in HEX.findall(decl))
    cnt.update(norm(h) for h in HEX.findall(body))
    return cnt


def report_colours(page_name: str) -> collections.Counter:
    rep = ROOT / "fabric/rpt_sales_review.Report"
    cnt: collections.Counter = collections.Counter()
    files = list((rep / "definition/pages" / page_name).rglob("*.json")) + list((rep / "StaticResources/RegisteredResources").glob("*.json"))
    for f in files:
        cnt.update(norm(h) for h in HEX.findall(f.read_text(encoding="utf-8")))
    return cnt


def main() -> int:
    page = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    names = {1: "summary", 2: "growth", 3: "customers", 4: "customer-detail"}
    h, r = html_colours(page), report_colours(names[page])
    missing = {c: n for c, n in h.items() if c not in r}
    extra = {c: n for c, n in r.items() if c not in h}
    shared = sorted(set(h) & set(r))
    print(f"HTML page {page}: {len(h)} colours. Report page '{names[page]}' and theme: {len(r)} colours.\n")
    print("Missing in the report (HTML colour, uses in HTML):")
    for c, n in sorted(missing.items(), key=lambda x: -x[1]):
        print(f"  {c}  x{n}")
    print("\nExtra in the report (not in the HTML):")
    for c, n in sorted(extra.items(), key=lambda x: -x[1]):
        print(f"  {c}  x{n}")
    print("\nShared: " + ", ".join(shared))
    print(f"\nSummary: missing {len(missing)}, extra {len(extra)}, shared {len(shared)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
