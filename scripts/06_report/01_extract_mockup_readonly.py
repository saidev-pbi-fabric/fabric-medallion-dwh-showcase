"""
01_extract_mockup_readonly.py
What:     Reads docs/mockups/sales_review_mockup.html and writes one JSON file
          with, for each page: the canvas visuals (class "v ...", with their
          box from the inline style and their visible text) and the rows of
          the spec table under the canvas. Read only on the model: it does
          not call Fabric.
Needs:    Python 3 standard library.
Run:      python scripts/06_report/01_extract_mockup_readonly.py
Expected: prints the page count and the visual and spec row count per page,
          and writes docs/report-build/contract/mockup_extract.json.
"""
import json
import pathlib
import re
from html.parser import HTMLParser

SRC = pathlib.Path("docs/mockups/sales_review_mockup.html")
OUT = pathlib.Path("docs/report-build/contract/mockup_extract.json")


class Grab(HTMLParser):
    def __init__(self):
        super().__init__()
        self.pages = []
        self.stack = []  # (tag, kind)
        self.cur_page = None
        self.cur_visual = None
        self.cur_row = None
        self.cur_cell = None
        self.in_h2 = False
        self.depth_visual = 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = (a.get("class") or "").split()
        if tag == "h2":
            self.in_h2 = True
            self.cur_page = {"title": "", "visuals": [], "spec": []}
            self.pages.append(self.cur_page)
        if self.cur_page is not None:
            if tag == "div" and "v" in cls:
                box = {}
                for k in ("left", "top", "width", "height"):
                    m = re.search(rf"{k}:(-?\d+)px", a.get("style", ""))
                    if m:
                        box[k] = int(m.group(1))
                self.cur_visual = {"classes": cls, "box": box, "text": []}
                self.cur_page["visuals"].append(self.cur_visual)
                self.depth_visual = 1
            elif self.cur_visual is not None and tag == "div":
                self.depth_visual += 1
            if tag == "svg" and self.cur_visual is not None:
                self.cur_visual["has_svg"] = True
            if tag == "tr":
                self.cur_row = []
            if tag in ("td", "th") and self.cur_row is not None:
                self.cur_cell = []

    def handle_endtag(self, tag):
        if tag == "h2":
            self.in_h2 = False
        if self.cur_visual is not None and tag == "div":
            self.depth_visual -= 1
            if self.depth_visual <= 0:
                self.cur_visual = None
        if tag in ("td", "th") and self.cur_cell is not None and self.cur_row is not None:
            self.cur_row.append(" ".join(" ".join(self.cur_cell).split()))
            self.cur_cell = None
        if tag == "tr" and self.cur_row is not None and self.cur_page is not None:
            if self.cur_row:
                self.cur_page["spec"].append(self.cur_row)
            self.cur_row = None

    def handle_data(self, data):
        if self.in_h2 and self.cur_page is not None:
            self.cur_page["title"] += data
        if self.cur_cell is not None:
            self.cur_cell.append(data)
        elif self.cur_visual is not None and data.strip():
            self.cur_visual["text"].append(" ".join(data.split()))


def main():
    g = Grab()
    g.feed(SRC.read_text(encoding="utf-8"))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(g.pages, indent=1, ensure_ascii=False), encoding="utf-8")
    print(f"pages: {len(g.pages)}")
    for p in g.pages:
        print(f"  {p['title'].strip()}: {len(p['visuals'])} visuals, {len(p['spec'])} spec rows")


if __name__ == "__main__":
    main()
