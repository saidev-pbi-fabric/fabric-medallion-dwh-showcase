"""
tmdl_fix_descriptions.py
What:     Moves "description: text" property lines in TMDL files to the
          standard "/// text" line above the object (table, column, measure).
Needs:    Python 3, standard library.
Run:      python scripts/06_semantic/tmdl_fix_descriptions.py <tables folder>
Expected: prints the files it changed.
"""
import pathlib
import re
import sys

HEADER = re.compile(r"^(\t*)(table|column|measure|hierarchy)\b")
DESC = re.compile(r"^(\t+)description: (.*)$")

for path in sorted(pathlib.Path(sys.argv[1]).glob("*.tmdl")):
    lines = path.read_text(encoding="utf-8").split("\n")
    out = []
    changed = False
    for line in lines:
        m = DESC.match(line)
        if not m:
            out.append(line)
            continue
        indent = len(m.group(1)) - 1
        # find the header this property belongs to
        for i in range(len(out) - 1, -1, -1):
            h = HEADER.match(out[i])
            if h and len(h.group(1)) == indent:
                out.insert(i, "\t" * indent + "/// " + m.group(2))
                changed = True
                break
        else:
            raise SystemExit(f"no header for description in {path}: {line}")
    if changed:
        path.write_text("\n".join(out), encoding="utf-8")
        print("fixed", path.name)
