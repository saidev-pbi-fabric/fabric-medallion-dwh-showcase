#!/usr/bin/env bash
# 01_create_semantic_model_WRITE.sh
# What:     Creates the Direct Lake semantic model sm_dwh_sales in the learning
#           workspace from six gold tables (Fabric "Create Semantic Model" API,
#           OneLake sources mode). Fabric infers tables and columns; the rest
#           (names, relationships, measures) is added afterwards with the
#           Power BI modeling tool.
# Needs:    Azure CLI signed in with access to the workspace. bash, az.
# Run:      bash scripts/06_semantic/01_create_semantic_model_WRITE.sh
# Expected: HTTP 201 or 202 then the new model id printed by the list call.
set -euo pipefail

WS="<WORKSPACE_ID>"
WH="<WAREHOUSE_ID>"
FOLDER="<FOLDER_ID>"   # dwh_medallion
BASE="https://onelake.dfs.fabric.microsoft.com/${WS}/${WH}/Tables/gold"
BODY="$(mktemp)"

cat > "$BODY" <<JSON
{
  "displayName": "sm_dwh_sales",
  "description": "Direct Lake model on the gold layer of wh_dwh_medallion. Sales performance review (docs/semantic).",
  "folderId": "${FOLDER}",
  "creationPayload": {
    "oneLakeTables": [
      "${BASE}/fact_sales",
      "${BASE}/dim_customers",
      "${BASE}/dim_products",
      "${BASE}/dim_date",
      "${BASE}/ref_age_band",
      "${BASE}/ref_basket_type"
    ]
  }
}
JSON

az rest --method post \
  --url "https://api.fabric.microsoft.com/v1/workspaces/${WS}/semanticModels" \
  --resource "https://api.fabric.microsoft.com" \
  --headers "Content-Type=application/json" "x-ms-fabric-skill=semantic-model-authoring" \
  --body "@${BODY}" --verbose 2>&1 | grep -E "Response status|\"id\"|error|Location" || true

sleep 20
az rest --method get \
  --url "https://api.fabric.microsoft.com/v1/workspaces/${WS}/semanticModels" \
  --resource "https://api.fabric.microsoft.com" \
  --headers "x-ms-fabric-skill=semantic-model-authoring" \
  --query "value[?displayName=='sm_dwh_sales'].{id:id,name:displayName,folder:folderId}" -o json
