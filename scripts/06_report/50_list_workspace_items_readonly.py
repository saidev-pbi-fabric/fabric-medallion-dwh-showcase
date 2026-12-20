"""
50_list_workspace_items_readonly.py
What:     Lists every item and folder in the dev Fabric workspace with its type, name, id and folder.
          Read only.
Needs:    Azure CLI signed in; config.local.json; script 10 in the same folder (token and call helpers).
Run:      python scripts/06_report/50_list_workspace_items_readonly.py
Expected: a folder tree line per folder, then one line per item: type | name | id | folder.
"""
import importlib.util
import json
import pathlib

here = pathlib.Path(__file__).parent
spec = importlib.util.spec_from_file_location("s10", here / "10_publish_test_report_WRITE.py")
s10 = importlib.util.module_from_spec(spec)
spec.loader.exec_module(s10)
ws = json.load(open("config.local.json", encoding="utf-8"))["workspace_id"]
tok = s10.token()


def paged(url):
    out = []
    while url:
        _, _, r = s10.call("GET", url, tok)
        out += r.get("value", [])
        t = r.get("continuationToken")
        url = (url.split("?")[0] + f"?continuationToken={t}") if t else None
    return out


folders = {f["id"]: f for f in paged(f"{s10.FAB}/v1/workspaces/{ws}/folders?recursive=true")}


def path(fid):
    parts = []
    while fid:
        f = folders[fid]
        parts.append(f["displayName"])
        fid = f.get("parentFolderId")
    return "/".join(reversed(parts)) or "(root)"


print("FOLDERS:")
for fid in folders:
    print(" ", path(fid), fid)
print("ITEMS:")
for i in sorted(paged(f"{s10.FAB}/v1/workspaces/{ws}/items"), key=lambda x: (x.get("folderId") or "", x["type"], x["displayName"])):
    print(f"  {i['type']} | {i['displayName']} | {i['id']} | {path(i['folderId']) if i.get('folderId') else '(root)'}")
