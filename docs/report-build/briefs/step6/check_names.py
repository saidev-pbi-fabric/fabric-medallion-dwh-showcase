# Checks that every invoke name in the router catalog matches a SKILL.md name on disk.
import glob, os, re, sys
home = os.path.expanduser("~/.claude")
names = set()
for p in glob.glob(f"{home}/skills/*/SKILL.md") + glob.glob(f"{home}/plugins/cache/*/*/*/skills/*/SKILL.md"):
    m = re.search(r"^name:\s*(\S+)", open(p, encoding="utf-8", errors="replace").read(), re.M)
    if m:
        names.add(m.group(1).strip("'\""))
names.add("powerbi-skill-router")
cat = open(sys.argv[1], encoding="utf-8").read()
rows = [l for l in cat.splitlines() if l.startswith("| `")]
bad = []
for l in rows:
    inv = re.match(r"\| `([^`]+)`", l).group(1)
    if inv.split(":")[-1] not in names:
        bad.append(inv)
print(f"rows {len(rows)} | unknown names {len(bad)}: {bad}")
sys.exit(1 if bad else 0)
