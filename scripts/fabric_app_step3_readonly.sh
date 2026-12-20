#!/usr/bin/env bash
# What: Step 3/12 read-only checks: Fabric admin tenant settings (Apps, SQL database, semantic model query) and workspace capacity.
# Prerequisites: az login (Fabric API scope), curl, jq. Workspace id comes from env WS (not stored in the repo).
# Run: WS=<id> bash scripts/fabric_app_step3_readonly.sh
# Expected: lines for each matching tenant setting (enabled true/false) or a 403 if the account is not a Fabric admin.
set -u
TOKEN=$(az account get-access-token --resource https://api.fabric.microsoft.com --query accessToken -o tsv)
echo "== tenant settings (admin API) =="
curl -s -w "\nHTTP %{http_code}\n" -H "Authorization: Bearer $TOKEN" https://api.fabric.microsoft.com/v1/admin/tenantsettings -o /tmp/ts.json
jq -r '.tenantSettings[]? | select(.settingName|test("App|SqlDatabase|SQLDatabase|SemanticModel|Rayfin|Horizon|Postgres";"i")) | "\(.settingName) enabled=\(.enabled)"' /tmp/ts.json 2>/dev/null || head -c 400 /tmp/ts.json
echo "== workspace =="
curl -s -H "Authorization: Bearer $TOKEN" https://api.fabric.microsoft.com/v1/workspaces/$WS | jq '{capacityAssignmentProgress,capacityRegion,hasCapacity:(.capacityId!=null)}'
echo "== item types in workspace (apps / sql dbs) =="
curl -s -H "Authorization: Bearer $TOKEN" https://api.fabric.microsoft.com/v1/workspaces/$WS/items | jq -r '[.value[].type]|group_by(.)|map("\(.[0]) x\(length)")|.[]'
