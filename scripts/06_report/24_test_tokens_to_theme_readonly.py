"""Check the theme generator uses the shared tokens.

Prerequisites: Python 3, standard library, and the theme generator beside this file.
Run: python scripts/06_report/24_test_tokens_to_theme_readonly.py
Expected: unittest reports all tests passing without writing test files.
"""
import importlib.util
import json
from pathlib import Path
import unittest

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("theme_generator", HERE / "24_tokens_to_theme_WRITE.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class ThemeTest(unittest.TestCase):
    def test_generated_values_follow_tokens(self):
        tokens = json.loads(MODULE.TOKENS.read_text(encoding="utf-8"))
        theme = MODULE.make_theme(tokens)
        self.assertEqual(theme["dataColors"], [tokens["colors"][key] for key in ("accent", "series_dark", "series_light")])
        self.assertEqual(theme["foreground"], tokens["colors"]["text"])
        self.assertEqual(theme["textClasses"]["label"]["fontFace"], tokens["fonts"][0])


if __name__ == "__main__":
    unittest.main()

