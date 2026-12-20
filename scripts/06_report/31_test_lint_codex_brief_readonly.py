"""
31_test_lint_codex_brief_readonly.py
What:     Tests the brief lint: one brief that passes and one that fails for each rule.
Run:      python scripts/06_report/31_test_lint_codex_brief_readonly.py
Expected: "PASS: brief lint tests".
"""
import importlib.util, pathlib, unittest
spec = importlib.util.spec_from_file_location("l", pathlib.Path(__file__).parent / "31_lint_codex_brief_readonly.py")
l = importlib.util.module_from_spec(spec); spec.loader.exec_module(l)
GOOD = ("PART 1: x. Do not stop. Never run bare python. Do not commit. Real project practice (x). "
        "Edge cannot start here. Quote the PASS lines.")
class T(unittest.TestCase):
    def test_good(self): self.assertEqual([], l.lint(GOOD))
    def test_each_missing(self):
        for name, pat in l.REQUIRED.items():
            bad = GOOD
            for phrase in ["PART 1", "Do not stop", "Never run bare python", "Do not commit", "Real project practice", "Edge cannot start", "Quote the PASS"]:
                pass
        cases = {"do not stop": GOOD.replace("Do not stop", "x"), "no commit": GOOD.replace("Do not commit", "x"),
                 "no bare python": GOOD.replace("Never run bare python", "x"), "real project practice": GOOD.replace("Real project practice", "x"),
                 "edge note": GOOD.replace("Edge cannot start", "x"), "quote PASS lines": GOOD.replace("Quote the PASS", "x"),
                 "numbered parts": GOOD.replace("PART 1", "x")}
        for name, text in cases.items():
            with self.subTest(rule=name): self.assertTrue(any(name in p for p in l.lint(text)))
    def test_conflict(self): self.assertTrue(any("conflict" in p for p in l.lint(GOOD + " at most 8 visuals. at most 10 visuals.")))
if __name__ == "__main__":
    r = unittest.main(exit=False).result
    if r.wasSuccessful(): print("PASS: brief lint tests")
