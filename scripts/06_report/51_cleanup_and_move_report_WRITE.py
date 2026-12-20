"""
51_cleanup_and_move_report_WRITE.py
What:     (1) Moves the report "Sales Review" into the workspace folder dwh_medallion, next to its
          semantic model. (2) Deletes exactly two test reports by id AND name: zz_test_lab and
          zz_test_layers. Nothing else is deleted. The report Sales Review must exist and must be
          in the folder before any delete runs.
          WRITE: changes the workspace; the deletes cannot be undone from this script.
Needs:    Azure CLI signed in; config.local.json; script 10 in the same folder (helpers).
Run:      python scripts/06_report/51_cleanup_and_move_report_WRITE.py
Expected: "moved", two "deleted" lines, then a read-back listing the reports and the folder of Sales Review.
Approval: Saidev, 2026-12-13: "remove the duplicate and test files and also move the report into the
          right location".
"""
import importlib.util
import json
import pathlib
import sys
import urllib.request

here = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("s10", here / "10_publish_test_report_WRITE.py")
s10 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s10)

REPORT = ("Sales Review", "<REPORT_ID>")
FOLDER_ID = "<FOLDER_ID>"   # dwh_medallion
TO_DELETE = [("zz_test_lab", "<ID>"),
             ("zz_test_layers", "<ID>")]

cfg = json.load(open("config.local.json", encoding="utf-8"))
ws = cfg["workspace_id"]
tok = s10.token()
_, _, w = s10.call("GET", f"{s10.FAB}/v1/workspaces/{ws}", tok)
if w.get("displayName") != cfg["workspace_name"]:
    sys.exit("STOP: workspace name does not match config")
_, _, r = s10.call("GET", f"{s10.FAB}/v1/workspaces/{ws}/reports/{REPORT[1]}", tok)
if r.get("displayName") != REPORT[0]:
    sys.exit(f"STOP: report {REPORT[1]} is '{r.get('displayName')}', expected '{REPORT[0]}'")
_, _, fd = s10.call("GET", f"{s10.FAB}/v1/workspaces/{ws}/folders/{FOLDER_ID}", tok)
if fd.get("displayName") != "dwh_medallion":
    sys.exit("STOP: target folder is not dwh_medallion")

st, h, b = s10.call("POST", f"{s10.FAB}/v1/workspaces/{ws}/items/{REPORT[1]}/move", tok, {"targetFolderId": FOLDER_ID})
s10.wait(st, h, tok)
_, _, items = s10.call("GET", f"{s10.FAB}/v1/workspaces/{ws}/items", tok)
mine = [i for i in items.get("value", []) if i["id"] == REPORT[1]]
if not mine or mine[0].get("folderId") != FOLDER_ID:
    sys.exit("STOP: the report is not in the folder after the move; no delete was run")
print("moved: Sales Review is now in dwh_medallion")

for name, rid in TO_DELETE:
    _, _, rep = s10.call("GET", f"{s10.FAB}/v1/workspaces/{ws}/reports/{rid}", tok)
    if rep.get("displayName") != name or not name.startswith("zz_test_"):
        sys.exit(f"STOP: {rid} is '{rep.get('displayName')}', not '{name}'; nothing deleted for it")
    req = urllib.request.Request(f"{s10.FAB}/v1/workspaces/{ws}/reports/{rid}", method="DELETE",
                                 headers={"Authorization": f"Bearer {tok}"})
    with urllib.request.urlopen(req) as resp:
        print(f"deleted {name} (HTTP {resp.status})")

_, _, items = s10.call("GET", f"{s10.FAB}/v1/workspaces/{ws}/items", tok)
gone = {rid for _, rid in TO_DELETE} & {i["id"] for i in items["value"]}
if gone:
    sys.exit(f"STOP: deleted reports still listed: {sorted(gone)}")
print("reports now:", ", ".join(sorted(i["displayName"] for i in items["value"] if i["type"] == "Report")))
print("Sales Review folder id matches dwh_medallion:",
      [i for i in items["value"] if i["id"] == REPORT[1]][0].get("folderId") == FOLDER_ID)
