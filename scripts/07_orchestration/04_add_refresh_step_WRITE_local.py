# What: adds the RefreshModel step (Power BI semantic model refresh) after CheckGold in a local copy
#       of the pipeline definition. No Fabric call here. The connection stays empty: Saidev picks it in the UI.
# Prereq: pipeline-content.json exported from Fabric into <in_dir>.
# Run: py scripts/07_orchestration/04_add_refresh_step_WRITE_local.py <in_dir> <out_dir>
# Output: <out_dir>/pipeline-content.json and .platform, ready for update-item-definition.
import json, shutil, sys
from pathlib import Path

WORKSPACE = "<WORKSPACE_ID>"
MODEL = "<MODEL_ID>"  # sm_dwh_sales

src, dst = Path(sys.argv[1]), Path(sys.argv[2])
dst.mkdir(parents=True, exist_ok=True)
doc = json.loads((src / "pipeline-content.json").read_text(encoding="utf-8"))
acts = doc["properties"]["activities"]
if any(a["name"] == "RefreshModel" for a in acts):
    sys.exit("RefreshModel already exists, stop")

acts.append({
    "name": "RefreshModel",
    "type": "PBISemanticModelRefresh",
    "dependsOn": [{"activity": "CheckGold", "dependencyConditions": ["Succeeded"]}],
    "policy": {"timeout": "0.02:00:00", "retry": 0, "retryIntervalInSeconds": 30,
               "secureOutput": False, "secureInput": False},
    "typeProperties": {
        "method": "post",
        "waitOnCompletion": True,
        "operationType": "SemanticModelRefresh",
        "groupId": WORKSPACE,
        "datasetId": MODEL,
    },
})
(dst / "pipeline-content.json").write_text(json.dumps(doc, indent=2), encoding="utf-8")
shutil.copy(src / ".platform", dst / ".platform")
print("activities:", [a["name"] for a in acts])
