"""
13_codex_usage_readonly.py
What:     Reads the Codex session records of one day (default: today) and shows, per model and per
          kind of job (build, review, other), the number of sessions and the tokens used.
          Read only. Kind comes from the sandbox: read-only is a review, workspace-write is a build.
Needs:    Python 3 standard library; Codex session files under ~/.codex/sessions.
Run:      python scripts/06_report/13_codex_usage_readonly.py [YYYY-MM-DD]
Expected: a table of model x kind with sessions, input, cached input, output tokens.
"""
import collections
import datetime
import json
import pathlib
import sys

day = sys.argv[1] if len(sys.argv) > 1 else datetime.date.today().isoformat()
root = pathlib.Path.home() / ".codex/sessions" / day.replace("-", "/")
agg = collections.defaultdict(lambda: [0, 0, 0, 0])
for f in sorted(root.glob("rollout-*.jsonl")):
    model, sandbox, last = "?", "?", None
    for line in f.open(encoding="utf-8", errors="replace"):
        try:
            e = json.loads(line)
        except ValueError:
            continue
        p = e.get("payload", {}) or {}
        if p.get("model") and model == "?":
            model = p["model"]
        sp = p.get("sandbox_policy")
        if sp and sandbox == "?":
            sandbox = sp.get("type", "?")
        if p.get("type") == "token_count" and p.get("info"):
            last = p["info"].get("total_token_usage") or last
    kind = "review (read-only)" if sandbox == "read-only" else ("build (writes files)" if sandbox == "workspace-write" else sandbox)
    a = agg[(model, kind)]
    a[0] += 1
    if last:
        a[1] += last.get("input_tokens", 0)
        a[2] += last.get("cached_input_tokens", 0)
        a[3] += last.get("output_tokens", 0)
print(f"Codex sessions on {day}")
print(f"{'model':16} {'kind':22} {'sessions':>8} {'input':>12} {'cached':>12} {'output':>10}")
for (m, k), a in sorted(agg.items()):
    print(f"{m:16} {k:22} {a[0]:>8} {a[1]:>12,} {a[2]:>12,} {a[3]:>10,}")
