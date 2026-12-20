# What: tries to list the signed-in user's Teams chats through Microsoft Graph, to find a chat id. Read only.
# Prereq: az login done.
# Run: py scripts/07_orchestration/15_list_my_chats_readonly.py
# Output: the HTTP result, and the chat type and member count of each chat (no names or ids printed).
import json, subprocess, urllib.request, urllib.error
tok = subprocess.run(["az", "account", "get-access-token", "--resource", "https://graph.microsoft.com",
                      "--query", "accessToken", "-o", "tsv"], capture_output=True, text=True, shell=True).stdout.strip()
try:
    r = json.load(urllib.request.urlopen(urllib.request.Request(
        "https://graph.microsoft.com/v1.0/me/chats?$top=20", headers={"Authorization": f"Bearer {tok}"})))
    for c in r.get("value", []):
        print(c.get("chatType"), "| topic set:", bool(c.get("topic")))
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read()[:200])
