"""
31_lint_codex_brief_readonly.py
What:     Checks a Codex brief file before it is sent. Fails if a required line is missing:
          numbered PART or deliverable list, "Do not stop", "Never run bare python", "Do not commit",
          "Real project practice", "Edge cannot start" note, and a quoted-PASS instruction.
          Also warns if the brief names two different "at most N visuals" limits.
Needs:    Python 3 standard library.
Run:      python scripts/06_report/31_lint_codex_brief_readonly.py scratch/v2i_prompt.txt
Expected: "PASS: brief lint" and exit code 0; otherwise one line per missing rule and exit code 1.
Why:      lessons L14 to L17 (docs/report-build/lessons/LESSONS.md), made a check so the rules are not only text.
"""
import re
import sys
import pathlib

REQUIRED = {
    "numbered parts": r"(PART \d|^\s*1\.|Do ONLY these)",
    "do not stop": r"(?i)do not stop",
    "no bare python": r"(?i)never run bare python",
    "no commit": r"(?i)do not commit",
    "real project practice": r"Real project practice",
    "edge note": r"(?i)edge cannot start",
    "quote PASS lines": r"(?i)(quote|print).{0,60}PASS",
}


def lint(text):
    problems = [f"missing: {name}" for name, pat in REQUIRED.items() if not re.search(pat, text, re.M)]
    limits = set(re.findall(r"(?i)(?:at most|no more than|limit(?: is| of)?)\s+(\d+)\s+visuals", text))
    if len(limits) > 1:
        problems.append("conflict: several visual limits named: " + ", ".join(sorted(limits)))
    return problems


if __name__ == "__main__":
    probs = lint(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    for p in probs:
        print("FAIL", p)
    print("PASS: brief lint" if not probs else f"{len(probs)} problem(s)")
    sys.exit(1 if probs else 0)
