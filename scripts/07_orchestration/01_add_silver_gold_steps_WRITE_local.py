# What: adds LoadSilver > CheckSilver > LoadGold > CheckGold after CheckBronze
#       to a local copy of the pipeline definition (no Fabric call here).
# Prereq: pipeline-content.json exported from Fabric into <in_dir>.
# Run: py scripts/07_orchestration/01_add_silver_gold_steps_WRITE_local.py <in_dir> <out_dir>
# Output: <out_dir>/pipeline-content.json and .platform, ready for update-item-definition.
import copy, json, shutil, sys
from pathlib import Path

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
dst.mkdir(parents=True, exist_ok=True)
doc = json.loads((src / "pipeline-content.json").read_text(encoding="utf-8"))
acts = doc["properties"]["activities"]
names = [a["name"] for a in acts]
template = next(a for a in acts if a["name"] == "CheckBronze")

steps = [("LoadSilver", "[silver].[load_silver]"), ("CheckSilver", "[silver].[check_silver]"),
         ("LoadGold", "[gold].[load_gold]"), ("CheckGold", "[gold].[check_gold]")]
prev = "CheckBronze"
for name, proc in steps:
    if name in names:
        sys.exit(f"{name} already exists, stop")
    a = copy.deepcopy(template)
    a["name"] = name
    a["dependsOn"] = [{"activity": prev, "dependencyConditions": ["Succeeded"]}]
    a["typeProperties"]["storedProcedureName"]["value"] = proc
    acts.append(a)
    prev = name

(dst / "pipeline-content.json").write_text(json.dumps(doc, indent=2), encoding="utf-8")
shutil.copy(src / ".platform", dst / ".platform")
print("activities:", [a["name"] for a in acts])
