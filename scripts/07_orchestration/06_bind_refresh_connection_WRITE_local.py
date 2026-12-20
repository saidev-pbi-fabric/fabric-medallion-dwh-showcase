# What: sets the connection id on the RefreshModel step in a local copy of the pipeline definition.
# Prereq: pipeline-content.json exported into <in_dir> with a RefreshModel step.
# Run: py scripts/07_orchestration/06_bind_refresh_connection_WRITE_local.py <in_dir> <out_dir> <connection_id>
# Output: <out_dir>/pipeline-content.json and .platform, ready for update-item-definition.
import json, shutil, sys
from pathlib import Path

src, dst, conn = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3]
dst.mkdir(parents=True, exist_ok=True)
doc = json.loads((src / "pipeline-content.json").read_text(encoding="utf-8"))
act = next(a for a in doc["properties"]["activities"] if a["name"] == "RefreshModel")
act["externalReferences"] = {"connection": conn}
(dst / "pipeline-content.json").write_text(json.dumps(doc, indent=2), encoding="utf-8")
shutil.copy(src / ".platform", dst / ".platform")
print("bound", conn, "to", act["name"])
