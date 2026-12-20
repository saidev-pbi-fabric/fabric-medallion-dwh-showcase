"""
14_check_layer_readonly.py: check that one report layer was built by the agreed process.

What it does (read-only, changes no report file):
  Reads a layer build record (JSON) and the report folder, then checks:
    0. Plan first: the record was committed alone, before the build (that commit is the base), and
                   its allowed paths, rules and lookup commands were not changed afterwards.
    A. Scope:      every report file changed since the record commit is in the layer's allowed paths.
    B. Rules:      every changed visual cites at least one Microsoft skill rule and one Data Goblin rule.
                   Each quote must appear in the named skill file, exact case; only line breaks and
                   repeated spaces are ignored (the guides wrap long lines). pbir-cli rules do not count.
    C. Lookups:    every changed visual has at least one saved `powerbi-report-author` lookup
                   (catalog, formatting, expr or theme). The check runs each lookup again and the
                   result must equal the saved output.
    D. Validator:  runs `powerbi-report-author validate` again and fails on any error in a changed file,
                   except a rule listed in layers/validator_exceptions.json (committed; reason, proof, who decided).
    E. No drift:   every changed file still has the hash saved in the record after validation
                   (an edit after validation, by hand or otherwise, fails here). A deleted file needs
                   the hash value "deleted".
    G. Lessons:    a build with fix rounds lists lesson ids from docs/report-build/lessons/LESSONS.md, or 'none: <reason>'.
    F. Stop rule:  a failed layer with 2 or more fix rounds gives STOP (review the process first).
  The visual match against the HTML mock-up is a separate check (screenshot), not this one.

Limits: the record is written by the builder. Check 0 and the reruns in C and D stop most shortcuts,
but the check cannot prove that a cited rule was applied well. The screenshot and the Codex review do that.

Prerequisites:
  - Python 3.10+, git on PATH, `powerbi-report-author` on PATH (npm global install).
  - The report folder is tracked in git before the record commit.
  - A layer record, format in docs/report-build/20_layer-build-plan.md.

How to run:
  python scripts/06_report/14_check_layer_readonly.py docs/report-build/layers/04_card-sales.json

Expected output:
  One line per check (PASS or FAIL with reasons), then a final line:
  "LAYER <name>: PASS", "LAYER <name>: FAIL" or "LAYER <name>: STOP". Exit code 0 only on PASS.
"""
import fnmatch
import hashlib
import json
import re
import shlex
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

HOME = Path.home()
RULE_ROOTS = {
    "msft": HOME / ".claude/skills-for-fabric/plugins/powerbi-authoring/skills/powerbi-report-cli",
    "goblin": HOME / ".claude/plugins/marketplaces/power-bi-agentic-development/plugins/reports/skills",
}
# PBIR CLI is out of scope (Saidev, 2026-12-12): its skill folder does not count as a rule source.
EXCLUDED_RULE_DIRS = {"pbir-cli"}
LOOKUP_SUBCOMMANDS = {"catalog", "formatting", "expr", "theme"}
MAX_FIX_ROUNDS = 2
TOOL = shutil.which("powerbi-report-author") or "powerbi-report-author"


def norm(text: str) -> str:
    """Ignore line breaks and repeated spaces only. Case and wording must match."""
    return re.sub(r"\s+", " ", text).strip()


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def git(repo: Path, *args: str, check: bool = True) -> str:
    # utf-8: on Windows the default code page garbles non-ASCII text in records (found 2026-12-12).
    out = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True,
                         encoding="utf-8", errors="replace", check=check)
    return out.stdout


def visual_key(rel: str) -> str | None:
    """'definition/pages/summary/visuals/p1-card/visual.json' -> 'summary/p1-card'."""
    m = re.match(r"definition/pages/([^/]+)/visuals/([^/]+)/", rel)
    return f"{m.group(1)}/{m.group(2)}" if m else None


def run_tool(args: list[str], out_file: Path, need_ok: bool = True) -> dict | None:
    """Run the tool into a fresh file. need_ok: a non-zero exit counts as no output.
    The validator exits non-zero whenever any file in the report has an error, so it uses need_ok=False."""
    out_file.unlink(missing_ok=True)
    proc = subprocess.run([TOOL, *args, "--out", str(out_file)], capture_output=True, text=True)
    if need_ok and proc.returncode != 0:
        return None
    try:
        return json.loads(out_file.read_text(encoding="utf-8"))
    except Exception:
        return None


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    rec_path = Path(sys.argv[1]).resolve()
    rec = json.loads(rec_path.read_text(encoding="utf-8"))
    root = rec_path.parent
    rd = Path(rec["report_dir"])
    report_dir = rd if rd.is_absolute() else (root / rd).resolve()
    name = rec.get("layer", rec_path.stem)
    fails: dict[str, list[str]] = {k: [] for k in "0ABCDEG"}

    repo = Path(git(report_dir, "rev-parse", "--show-toplevel").strip()).resolve()
    rel_report = report_dir.resolve().relative_to(repo).as_posix()
    rel_record = rec_path.relative_to(repo).as_posix()

    # 0. Plan first: the base is the commit that added the record. It must change no report file,
    #    and the allowed paths, rules and lookup commands must not change after it.
    added = git(repo, "log", "--diff-filter=A", "--format=%H", "--", rel_record).split()
    if not added:
        print(f"LAYER {name}: FAIL (record is not committed: commit the record before the build)")
        return 1
    base = added[-1]
    if git(repo, "diff", "--name-only", f"{base}^", base, "--", rel_report, check=False).strip():
        fails["0"].append("the record commit also changed report files: commit the record alone first")
    base_rec = json.loads(git(repo, "show", f"{base}:{rel_record}"))
    for key in ("report_dir", "allowed_paths", "rules"):
        if base_rec.get(key) != rec.get(key):
            fails["0"].append(f"'{key}' changed after the record commit")
    if [l.get("command") for l in base_rec.get("lookups", [])] != [l.get("command") for l in rec.get("lookups", [])]:
        fails["0"].append("lookup commands changed after the record commit")
    if git(repo, "ls-tree", "-r", "--name-only", base, "--", rel_report).strip() == "":
        fails["0"].append("report folder is not tracked at the record commit")

    tracked = git(repo, "diff", "--name-only", base, "--", rel_report).splitlines()
    untracked = git(repo, "ls-files", "--others", "--exclude-standard", "--", rel_report).splitlines()
    prefix = rel_report + "/"
    changed = sorted({f[len(prefix):] for f in set(tracked) | set(untracked) if f.startswith(prefix)})
    existing = [c for c in changed if (report_dir / c).exists()]
    deleted = [c for c in changed if c not in existing]
    visuals = sorted({v for v in (visual_key(c) for c in changed) if v})

    # A. Scope
    for c in changed:
        if not any(fnmatch.fnmatchcase(c, pat) for pat in rec["allowed_paths"]):
            fails["A"].append(f"out of scope: {c}")

    # B. Rules
    rules = rec.get("rules", [])
    for r in rules:
        src_root = RULE_ROOTS.get(r.get("source", ""))
        if not src_root:
            fails["B"].append(f"unknown rule source: {r.get('source')}")
            continue
        src = (src_root / r.get("file", "")).resolve()
        if src_root.resolve() not in src.parents or not src.is_file():
            fails["B"].append(f"rule file not found under the {r['source']} skill: {r.get('file')}")
            continue
        if {p.lower() for p in src.relative_to(src_root.resolve()).parts} & EXCLUDED_RULE_DIRS:
            fails["B"].append(f"rule from out-of-scope skill: {r['file']}")
            continue
        q = norm(r.get("quote", ""))
        if len(q) < 15 or q not in norm(src.read_text(encoding="utf-8")):
            fails["B"].append(f"quote not in source (or under 15 chars): {r['file']}: {q[:60]}")
    for v in visuals:
        srcs = {r.get("source") for r in rules if r.get("visual") == v}
        for need in ("msft", "goblin"):
            if need not in srcs:
                fails["B"].append(f"{v}: no {need} rule cited")

    # Documented validator exceptions: a committed file, unchanged since its commit (check 0), each with reason and proof.
    exc_file = rec_path.parent / "validator_exceptions.json"
    exc_rel = exc_file.relative_to(repo).as_posix()
    exception_keys: set[tuple[str, str]] = set()
    notes: list[str] = []
    if exc_file.exists():
        if git(repo, "status", "--porcelain", "--", exc_rel, check=False).strip() or not git(repo, "ls-files", "--", exc_rel).strip():
            fails["0"].append("validator_exceptions.json is not committed or was edited after its commit")
        else:
            for e in json.loads(exc_file.read_text(encoding="utf-8")).get("exceptions", []):
                if e.get("reason") and e.get("evidence") and e.get("decided"):
                    exception_keys.add((e["code"], e["file"]))
    with tempfile.TemporaryDirectory() as td:
        tmp = Path(td)
        # C. Lookups: rerun and compare
        for v in visuals:
            lk = [l for l in rec.get("lookups", []) if l.get("visual") == v]
            if not lk:
                fails["C"].append(f"{v}: no lookup recorded")
            for i, l in enumerate(lk):
                parts = shlex.split(str(l.get("command", "")))
                if len(parts) < 2 or parts[0] != "powerbi-report-author" or parts[1] not in LOOKUP_SUBCOMMANDS:
                    fails["C"].append(f"{v}: not an allowed lookup command: {l.get('command')}")
                    continue
                try:
                    saved = json.loads((root / l.get("out", "")).read_text(encoding="utf-8"))["data"]
                except Exception:
                    fails["C"].append(f"{v}: saved lookup output missing or not tool output: {l.get('out')}")
                    continue
                fresh = run_tool(parts[1:], tmp / f"lk_{v.replace('/', '_')}_{i}.json")
                if not fresh or fresh.get("data") != saved:
                    fails["C"].append(f"{v}: lookup rerun does not match saved output: {l.get('command')}")

        # D. Validator: rerun, do not trust the record
        val = run_tool(["validate", str(report_dir)], tmp / "val.json", need_ok=False)
    data = val.get("data") if isinstance(val, dict) else None
    if (not isinstance(data, dict) or not isinstance(data.get("errorCount"), int)
            or (data["errorCount"] > 0 and not isinstance(data.get("diagnostics"), dict))):
        fails["D"].append("validator did not run or its output is incomplete")
    else:
        changed_abs = {str((report_dir / c).resolve()).lower() for c in existing}
        for code, block in (data.get("diagnostics") or {}).items():
            if block.get("severity") != "error":
                continue
            for item in block.get("items", []):
                if not item.get("file"):
                    fails["D"].append(f"{code}: error with no file, cannot clear it: {item.get('message', '')[:90]}")
                    continue
                f = Path(item["file"])
                f = (f if f.is_absolute() else report_dir / f).resolve()
                if str(f).lower() in changed_abs:
                    rel = f.relative_to(report_dir.resolve()).as_posix() if report_dir.resolve() in f.parents else f.name
                    if (code, rel) in exception_keys:
                        notes.append(f"exception used: {code} on {rel}")
                        continue
                    fails["D"].append(f"{code}: {f.parent.name}/{f.name}: {item.get('message', '')[:90]}")

    # E. No drift after validation
    hashes = rec.get("validation", {}).get("file_hashes", {})
    for c in existing:
        if c not in hashes:
            fails["E"].append(f"no hash recorded: {c}")
        elif hashes[c] != sha256(report_dir / c):
            fails["E"].append(f"changed after validation: {c}")
    for c in deleted:
        if hashes.get(c) != "deleted":
            fails["E"].append(f"deleted file not recorded as deleted: {c}")

    # G. Lessons: a build with fix rounds must name the lessons it taught (ids in the lessons log) or say why none.
    rounds = int(rec.get("fix_rounds", 0))
    if rounds > 0:
        lessons = rec.get("lessons")
        log = rec_path.parent.parent / "lessons" / "LESSONS.md"
        if isinstance(lessons, str) and lessons.startswith("none:") and len(lessons) > 12:
            pass
        elif isinstance(lessons, list) and lessons:
            text = log.read_text(encoding="utf-8") if log.exists() else ""
            for lid in lessons:
                if f"| {lid} |" not in text:
                    fails["G"].append(f"lesson {lid} is not in docs/report-build/lessons/LESSONS.md")
        else:
            fails["G"].append("fix_rounds is above 0: add a 'lessons' list of lesson ids, or 'none: <reason>'")

    labels = {"0": "Plan first", "A": "Scope", "B": "Rules cited", "C": "Lookups",
              "D": "Validator", "E": "No drift", "G": "Lessons"}
    print(f"Layer {name}: {len(changed)} changed file(s), {len(visuals)} visual(s)")
    for k in "0ABCDEG":
        print(f"{k}. {labels[k]}: {'PASS' if not fails[k] else 'FAIL'}")
        for msg in fails[k][:15]:
            print(f"   - {msg}")
        if len(fails[k]) > 15:
            print(f"   - ... {len(fails[k]) - 15} more")

    for n in notes:
        print(f"   note: {n}")
    rounds = int(rec.get("fix_rounds", 0))
    failed = any(fails.values())
    verdict = ("STOP" if rounds >= MAX_FIX_ROUNDS else "FAIL") if failed else "PASS"
    print(f"F. Fix rounds: {rounds} of {MAX_FIX_ROUNDS}")
    print(f"LAYER {name}: {verdict}")
    return 0 if verdict == "PASS" else 1


if __name__ == "__main__":
    sys.exit(main())
