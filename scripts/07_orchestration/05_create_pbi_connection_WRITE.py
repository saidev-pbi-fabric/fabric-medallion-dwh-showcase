# What: creates a Fabric connection of type Power BI semantic models that signs in with the
#       workspace identity of the project workspace. Used by the RefreshModel pipeline step.
# Prereq: az login done; the workspace identity exists. Needs permission to create connections.
# Run: py scripts/07_orchestration/05_create_pbi_connection_WRITE.py
# Output: prints the new connection id, or the full error text.
import json, subprocess, urllib.request, urllib.error

token = subprocess.run(
    ["az", "account", "get-access-token", "--resource", "https://api.fabric.microsoft.com",
     "--query", "accessToken", "-o", "tsv"], capture_output=True, text=True, shell=True).stdout.strip()
body = {
    "connectivityType": "ShareableCloud",
    "displayName": "conn_dwh_pbi_refresh",
    "connectionDetails": {"type": "PowerBIDatasets", "creationMethod": "PowerBIDatasets.Actions", "parameters": []},
    "privacyLevel": "Organizational",
    "credentialDetails": {
        "singleSignOnType": "None",
        "connectionEncryption": "NotEncrypted",
        "skipTestConnection": False,
        "credentials": {"credentialType": "WorkspaceIdentity"},
    },
}
req = urllib.request.Request("https://api.fabric.microsoft.com/v1/connections",
                             data=json.dumps(body).encode(), method="POST",
                             headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json"})
try:
    with urllib.request.urlopen(req) as r:
        d = json.load(r)
        print("created:", d.get("id"), d.get("displayName"), d.get("connectionDetails", {}).get("type"))
except urllib.error.HTTPError as e:
    print("HTTP", e.code, e.read().decode())
