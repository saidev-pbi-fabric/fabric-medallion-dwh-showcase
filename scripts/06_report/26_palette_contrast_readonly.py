"""What: prints WCAG contrast ratios for candidate report colours against white.
Prerequisites: Python 3, no packages.
How to run: python scripts/06_report/26_palette_contrast_readonly.py
Expected output: one line per colour with its ratio and PASS or FAIL.
Rules (WCAG 2.1): text needs 4.5 to 1, graphic marks (lines, bars) need 3 to 1 against white.
Read-only: changes no file."""

CANDIDATES = {
    "P1 sequential blue (ColorBrewer Blues)": {
        "2011 mark": "#4292c6", "2012 mark": "#2171b5", "2013 mark": "#08306b", "muted text": "#595959"},
    "P2 blue on grey (Tableau blue)": {
        "2011 mark": "#8c8c8c", "2012 mark": "#595959", "2013 mark": "#4e79a7", "2013 mark darker": "#3b6a9a", "muted text": "#595959"},
    "P3 teal on grey (ColorBrewer Dark2 teal, darkened)": {
        "2011 mark": "#8c8c8c", "2012 mark": "#595959", "2013 mark": "#13806a", "muted text": "#595959"},
    "P4 navy with amber insight (Okabe-Ito amber)": {
        "2011 mark": "#8c8c8c", "2012 mark": "#595959", "2013 mark": "#1f3a5f", "insight mark": "#b36b00", "muted text": "#595959"},
    "status": {"up text": "#1f7a4d", "down text": "#b83220", "main text": "#17171c"},
}


def lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b="#ffffff"):
    la, lb = lum(a), lum(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


for name, cols in CANDIDATES.items():
    print(name)
    for role, hexv in cols.items():
        need = 4.5 if "text" in role else 3.0
        r = ratio(hexv)
        print("  %-18s %s  %5.2f to 1  %s (need %.1f)" % (role, hexv, r, "PASS" if r >= need else "FAIL", need))
