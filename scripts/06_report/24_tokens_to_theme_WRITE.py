"""Generate a Power BI theme from the mock-up tokens.

Prerequisites: Python 3, standard library, and docs/mockups/tokens.json.
Run from the repository root: python scripts/06_report/24_tokens_to_theme_WRITE.py
Expected: writes docs/report-build/contract/mockup_theme_v2.json and prints its path.
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TOKENS = ROOT / "docs/mockups/tokens.json"
OUTPUT = ROOT / "docs/report-build/contract/mockup_theme_v2.json"


def make_theme(tokens):
    colors = tokens["colors"]
    return {
        "name": "Mockup v2",
        "dataColors": [colors["accent"], colors["series_dark"], colors["series_light"]],
        "background": colors["panel"],
        "foreground": colors["text"],
        "tableAccent": colors["accent"],
        "textClasses": {
            "label": {"fontFace": tokens["fonts"][0], "fontSize": 10},
            "title": {"fontFace": tokens["fonts"][1], "fontSize": 14},
        },
    }


def main():
    tokens = json.loads(TOKENS.read_text(encoding="utf-8"))
    OUTPUT.write_text(json.dumps(make_theme(tokens), indent=2) + "\n", encoding="utf-8")
    print(f"PASS: wrote {OUTPUT}")


if __name__ == "__main__":
    main()

