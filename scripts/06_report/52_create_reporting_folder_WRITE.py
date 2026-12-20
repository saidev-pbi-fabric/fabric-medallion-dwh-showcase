"""
52_create_reporting_folder_WRITE.py
What:     Creates the folder 04_reporting inside dwh_medallion (if it does not exist) and moves the
          semantic model sm_dwh_sales and the report Sales Review into it. Each item is checked by id
          and name before the move. Deletes nothing.
          WRITE: changes the workspace layout. Item ids do not change, so the report keeps its model link.
Needs:    Azure CLI signed in; config.local.json; script 10 in the same folder (helpers).
Run:      python scripts/06_report/52_create_reporting_folder_WRITE.py
Expected: "folder ready", two "moved" lines, and a read-back with the folder of each item.
Approval: Saidev, 2026-12-13: "yes create the 04_reporting folder".
"""
import importlib.util
import json
import pathlib
import sys

here = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("s10", here / "10_publish_test_report_WRITE.py")
s10 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s10)

PARENT = "<FOLDER_ID>"   # dwh_medallion
ITEMS = [("sm_dwh_sales", "<MODEL_ID>"), ("Sales Review", "<REPORT_ID>")]
cfg = json.load(open("config.local.json", encoding="utf-8"))
ws = cfg["workspace_id"]
tok = s10.token()
_, _, w = s10.call("GET", f"{s10.FAB}/v1/workspaces/{ws}", tok)
if w.get("displayName") != cfg["workspace_name"]:
    sys.exit("STOP: workspace name does not match config")
_, _, fl = s10.call("GET", f"{s10.FAB}/v1/workspaces/{ws}/folders?recursive=true", tok)
have = [f for f in fl["value"] if f["displayName"] == "04_reporting" and f.get("parentFolderId") == PARENT]
if have:
    fid = have[0]["id"]
else:
    _, _, nf = s10.call("POST", f"{s10.FAB}/v1/workspaces/{ws}/folders", tok, {"displayName": "04_reporting", "parentFolderId": PARENT})
    fid = nf["id"]
print("folder ready:", fid)
_, _, items = s10.call("GET", f"{s10.FAB}/v1/workspaces/{ws}/items", tok)
byid = {i["id"]: i for i in items["value"]}
for name, iid in ITEMS:
    if byid.get(iid, {}).get("displayName") != name:
        sys.exit(f"STOP: {iid} is not '{name}'")
for name, iid in ITEMS:
    st, h, b = s10.call("POST", f"{s10.FAB}/v1/workspaces/{ws}/items/{iid}/move", tok, {"targetFolderId": fid})
    s10.wait(st, h, tok)
    print("moved:", name)
_, _, items = s10.call("GET", f"{s10.FAB}/v1/workspaces/{ws}/items", tok)
for name, iid in ITEMS:
    cur = [i for i in items["value"] if i["id"] == iid][0]
    ok = cur.get("folderId") == fid
    print(f"read-back: {name} in 04_reporting = {ok}")
    if not ok:
        sys.exit(f"STOP: {name} is not in 04_reporting after the move")
