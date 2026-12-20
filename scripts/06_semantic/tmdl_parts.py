"""
tmdl_parts.py
What:     Converts between a Fabric item definition (JSON with base64 parts)
          and a folder of files.
            unpack <definition.json> <folder>   writes each part to the folder
            pack   <folder> <out.json>          builds an updateDefinition body
                                                (skips .platform)
Needs:    Python 3, standard library only.
Run:      python scripts/06_semantic/tmdl_parts.py unpack def.json fabric/x.SemanticModel
Expected: prints one line per file written or packed.
"""
import base64
import json
import pathlib
import sys


def unpack(src: str, dest: str) -> None:
    data = json.loads(pathlib.Path(src).read_text(encoding="utf-8"))
    parts = data["definition"]["parts"]
    root = pathlib.Path(dest).resolve()
    for part in parts:
        target = (root / part["path"]).resolve()
        if root not in target.parents:
            raise SystemExit(f"refused: part path {part['path']!r} leaves {root}")
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(base64.b64decode(part["payload"]))
        print("wrote", target)


def pack(src: str, out: str) -> None:
    root = pathlib.Path(src)
    parts = []
    for f in sorted(root.rglob("*")):
        if not f.is_file():
            continue
        rel = f.relative_to(root).as_posix()
        if rel == ".platform":
            continue
        parts.append({
            "path": rel,
            "payload": base64.b64encode(f.read_bytes()).decode("ascii"),
            "payloadType": "InlineBase64",
        })
        print("packed", rel)
    body = {"definition": {"parts": parts}}
    pathlib.Path(out).write_text(json.dumps(body), encoding="utf-8")


if __name__ == "__main__":
    if len(sys.argv) != 4 or sys.argv[1] not in ("unpack", "pack"):
        sys.exit(__doc__)
    (unpack if sys.argv[1] == "unpack" else pack)(sys.argv[2], sys.argv[3])
