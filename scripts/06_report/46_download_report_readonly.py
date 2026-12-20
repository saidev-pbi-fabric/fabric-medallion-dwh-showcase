"""
46_download_report_readonly.py
What:     Downloads the live definition of one Fabric report into a local folder, so manual edits
          made in the service can be compared with the repo. Read only.
Needs:    Azure CLI signed in; config.local.json in the repo root; Python 3 standard library;
          script 10 in the same folder (reused for the token and the call helpers).
Run:      python scripts/06_report/46_download_report_readonly.py <report id> <output folder>
Expected: "downloaded N files to <folder>". Exit 0.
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

if len(sys.argv) != 3:
    sys.exit(__doc__)
rid, out = sys.argv[1], pathlib.Path(sys.argv[2])
if out.exists() and any(out.iterdir()):
    sys.exit("STOP: output folder is not empty; use a new folder so stale files cannot mix in")
ws = json.load(open("config.local.json", encoding="utf-8"))["workspace_id"]
tok = s10.token()
status, headers, body = s10.call("POST", f"{s10.FAB}/v1/workspaces/{ws}/reports/{rid}/getDefinition", tok, {})
res = s10.wait(status, headers, tok) if status == 202 else body
n = 0
for p in res["definition"]["parts"]:
    f = out / p["path"]
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_bytes(base64.b64decode(p["payload"]))
    n += 1
print(f"downloaded {n} files to {out}")
