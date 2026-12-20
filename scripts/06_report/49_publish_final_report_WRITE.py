"""
49_publish_final_report_WRITE.py
What:     Publishes the local report folder to the dev Fabric workspace under its final name.
          Guards: the name must be on the allow list below; the workspace id must equal the one in
          config.local.json and its name must match; an existing report with the same name is
          replaced only when --update is given; it never deletes anything and never touches a
          zz_test_ report. Reads the definition back after the write and compares the file list.
          WRITE: changes the workspace. Use --check to only look, --verify to re-read the live definition without writing.
Needs:    Azure CLI signed in; config.local.json; Python 3 standard library; script 10 in the same
          folder (reused for the token and call helpers).
Run:      python scripts/06_report/49_publish_final_report_WRITE.py <report folder> "<name>" [--check|--update|--verify]
Expected: "published <name>: <id> ..., definition read back OK" and the URL. Exit 0; non-zero on failure.
"""
import base64
import importlib.util
import json
import pathlib
import sys

here = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("s10", here / "10_publish_test_report_WRITE.py")
s10 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s10)

ALLOWED = {"Sales Review"}   # Saidev, 2026-12-13: "yes publish it as Sales Review"

args = [a for a in sys.argv[1:] if not a.startswith("--")]
flags = {a for a in sys.argv[1:] if a.startswith("--")}
if len(args) != 2:
    sys.exit(__doc__)
folder, name = pathlib.Path(args[0]), args[1]
if name not in ALLOWED or name.startswith("zz_test_"):
    sys.exit(f"STOP: '{name}' is not on the allow list {sorted(ALLOWED)}")
cfg = json.load(open("config.local.json", encoding="utf-8"))
ws = cfg["workspace_id"]
tok = s10.token()
_, _, w = s10.call("GET", f"{s10.FAB}/v1/workspaces/{ws}", tok)
if w.get("displayName") != cfg["workspace_name"]:
    sys.exit(f"STOP: workspace is '{w.get('displayName')}', config expects '{cfg['workspace_name']}'")
reports, url = [], f"{s10.FAB}/v1/workspaces/{ws}/reports"
while url:
    _, _, lst = s10.call("GET", url, tok)
    reports += lst.get("value", [])
    t = lst.get("continuationToken")
    url = f"{s10.FAB}/v1/workspaces/{ws}/reports?continuationToken={t}" if t else None
print("workspace:", w.get("displayName"), "| reports:", ", ".join(sorted(r["displayName"] for r in reports)))
same = [r for r in reports if r["displayName"] == name]
if "--check" in flags:
    print(f"check only: {len(same)} report(s) named '{name}'")
    sys.exit(0)
if len(same) > 1:
    sys.exit(f"STOP: {len(same)} reports are named '{name}'")
if same and not (flags & {"--update", "--verify"}):
    sys.exit(f"STOP: '{name}' already exists ({same[0]['id']}); run again with --update to replace its definition")
parts = []
for f in sorted(folder.rglob("*")):
    if f.is_file() and f.name != ".platform":
        parts.append({"path": f.relative_to(folder).as_posix(),
                      "payload": base64.b64encode(f.read_bytes()).decode(), "payloadType": "InlineBase64"})
if not any(p["path"] == "definition.pbir" for p in parts):
    sys.exit("STOP: no definition.pbir in the folder")
if "--verify" in flags:
    if len(same) != 1:
        sys.exit("STOP: --verify needs exactly one report with that name")
    rid = same[0]["id"]
elif same:
    rid = same[0]["id"]
    st, h, b = s10.call("POST", f"{s10.FAB}/v1/workspaces/{ws}/reports/{rid}/updateDefinition", tok, {"definition": {"parts": parts}})
    s10.wait(st, h, tok)
else:
    st, h, b = s10.call("POST", f"{s10.FAB}/v1/workspaces/{ws}/reports", tok, {"displayName": name, "definition": {"parts": parts}})
    rid = (s10.wait(st, h, tok) or b).get("id")
if not rid:
    sys.exit("STOP: no report id returned")
_, _, back = s10.call("GET", f"{s10.FAB}/v1/workspaces/{ws}/reports/{rid}", tok)
if back.get("displayName") != name or back.get("workspaceId") != ws:
    sys.exit(f"STOP: read-back mismatch: {back}")
st, h, b = s10.call("POST", f"{s10.FAB}/v1/workspaces/{ws}/reports/{rid}/getDefinition", tok, {})
res = s10.wait(st, h, tok) if st == 202 else b
live = {p["path"] for p in res["definition"]["parts"] if p["path"] != ".platform"}
report_json = (folder / "definition" / "report.json").read_text(encoding="utf-8")
# the service drops registered resources that report.json does not reference; do not expect them back
sent = {p["path"] for p in parts
        if not (p["path"].startswith("StaticResources/RegisteredResources/") and p["path"].rsplit("/", 1)[-1] not in report_json)}
if sent - live:
    sys.exit(f"STOP: files missing after publish: {sorted(sent - live)[:5]}")
print(f"published {name}: {rid} ({len(parts)} files), definition read back OK")
print(f"https://app.powerbi.com/groups/{ws}/reports/{rid}")
