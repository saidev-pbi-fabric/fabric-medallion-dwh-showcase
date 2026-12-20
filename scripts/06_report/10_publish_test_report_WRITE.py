"""
10_publish_test_report_WRITE.py
What:     Publishes one local PBIR report folder to the dev Fabric workspace through the Fabric
          REST API. Creates the report, or replaces its definition if a report with the same
          name already exists. One script for every test arm, so the publish route is equal.
          WRITE: changes the workspace. It refuses any report name that does not start with
          "zz_test_", and it never deletes anything.
Needs:    Azure CLI signed in; config.local.json in the repo root (git-ignored; copy
          config.example.json and fill it in); Python 3 standard library.
Run:      python scripts/06_report/10_publish_test_report_WRITE.py <report folder> <report name>
Expected: "published <name>: <report id>" and the report URL. Exit 0. Non-zero on any failure.
"""
import base64
import json
import pathlib
import subprocess
import sys
import time
import urllib.error
import urllib.request

FAB = "https://api.fabric.microsoft.com"


def token() -> str:
    az = "az.cmd" if sys.platform == "win32" else "az"
    return subprocess.run([az, "account", "get-access-token", "--resource", FAB, "--query", "accessToken", "-o", "tsv"],
                          capture_output=True, text=True, check=True).stdout.strip()


def call(method, url, tok, body=None):
    data = json.dumps(body).encode() if body is not None else None
    req = urllib.request.Request(url, data=data, method=method,
                                 headers={"Authorization": f"Bearer {tok}", "Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req) as resp:
            raw = resp.read()
            return resp.status, resp.headers, (json.loads(raw) if raw else {})
    except urllib.error.HTTPError as exc:
        raise SystemExit(f"HTTP {exc.code} on {method} {url.split('/v1/')[-1]}: {exc.read().decode('utf-8', 'replace')[:600]}")


def wait(status, headers, tok):
    if status != 202:
        return None
    loc = headers.get("Location")
    if not loc:
        raise SystemExit("STOP: 202 response without a Location header")
    for _ in range(60):
        time.sleep(int(headers.get("Retry-After", "3")))
        s, h, b = call("GET", loc, tok)
        state = b.get("status")
        if state == "Succeeded":
            try:
                _, _, res = call("GET", loc + "/result", tok)
            except SystemExit:
                res = {}          # an update has no result body; the read-back below checks the report
            return res
        if state in ("Failed", "Cancelled"):
            raise SystemExit(f"operation {state}: {json.dumps(b)[:600]}")
    raise SystemExit("operation timed out after about 3 minutes")


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    folder, name = pathlib.Path(sys.argv[1]), sys.argv[2]
    if not name.startswith("zz_test_"):
        sys.exit("STOP: report name must start with zz_test_")
    cfg = json.load(open("config.local.json", encoding="utf-8"))
    ws = cfg["workspace_id"]
    parts = []
    for f in sorted(folder.rglob("*")):
        if f.is_file() and f.name != ".platform":
            parts.append({"path": f.relative_to(folder).as_posix(),
                          "payload": base64.b64encode(f.read_bytes()).decode(), "payloadType": "InlineBase64"})
    if not any(p["path"] == "definition.pbir" for p in parts):
        sys.exit("STOP: no definition.pbir in the folder")
    tok = token()
    _, _, w = call("GET", f"{FAB}/v1/workspaces/{ws}", tok)
    if w.get("displayName") != cfg["workspace_name"]:
        sys.exit(f"STOP: workspace is '{w.get('displayName')}', config expects '{cfg['workspace_name']}'")
    reports, url = [], f"{FAB}/v1/workspaces/{ws}/reports"
    while url:
        _, _, lst = call("GET", url, tok)
        reports += lst.get("value", [])
        tokn = lst.get("continuationToken")
        url = f"{FAB}/v1/workspaces/{ws}/reports?continuationToken={tokn}" if tokn else None
    same = [r for r in reports if r["displayName"] == name]
    if len(same) > 1:
        sys.exit(f"STOP: {len(same)} reports are named {name}; delete the extra ones by hand first")
    if same:
        rid = same[0]["id"]
        s, h, b = call("POST", f"{FAB}/v1/workspaces/{ws}/reports/{rid}/updateDefinition", tok, {"definition": {"parts": parts}})
        wait(s, h, tok)
    else:
        s, h, b = call("POST", f"{FAB}/v1/workspaces/{ws}/reports", tok, {"displayName": name, "definition": {"parts": parts}})
        res = wait(s, h, tok) or b
        rid = res.get("id")
    if not rid:
        sys.exit("STOP: no report id returned")
    _, _, back = call("GET", f"{FAB}/v1/workspaces/{ws}/reports/{rid}", tok)
    if back.get("displayName") != name or back.get("workspaceId") != ws:
        sys.exit(f"STOP: read-back mismatch: {back}")
    print(f"published {name}: {rid} ({len(parts)} files), read back OK")
    print(f"https://app.powerbi.com/groups/{ws}/reports/{rid}")


if __name__ == "__main__":
    main()
