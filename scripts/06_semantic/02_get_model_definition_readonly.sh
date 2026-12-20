#!/usr/bin/env bash
# 02_get_model_definition_readonly.sh
# What:     Downloads the TMDL definition of sm_dwh_sales and writes each part
#           to fabric/sm_dwh_sales.SemanticModel/ (the repo copy of the model).
# Needs:    Azure CLI signed in; python on PATH (script file, not interactive).
# Run:      bash scripts/06_semantic/02_get_model_definition_readonly.sh
# Expected: definition/*.tmdl files and definition.pbism under the folder.
set -euo pipefail
WS="<WORKSPACE_ID>"
SM="<MODEL_ID>"
OUT="${1:-fabric/sm_dwh_sales.SemanticModel}"
TMP="$(mktemp -d)"
HDR="x-ms-fabric-skill=semantic-model-authoring"
RES="https://api.fabric.microsoft.com"

LOC=$(az rest --method post --url "$RES/v1/workspaces/$WS/semanticModels/$SM/getDefinition?format=TMDL" \
  --resource "$RES" --headers "$HDR" --verbose 2>&1 | grep -oE "'Location': '[^']+'" | sed "s/'Location': '//; s/'$//" || true)

if [ -n "$LOC" ]; then
  for i in $(seq 1 30); do
    ST=$(az rest --method get --url "$LOC" --resource "$RES" --headers "$HDR" --query status -o tsv)
    [ "$ST" = "Succeeded" ] && break
    [ "$ST" = "Failed" ] && { echo "getDefinition failed"; exit 1; }
    sleep 3
  done
  az rest --method get --url "$LOC/result" --resource "$RES" --headers "$HDR" -o json > "$TMP/def.json"
else
  az rest --method post --url "$RES/v1/workspaces/$WS/semanticModels/$SM/getDefinition?format=TMDL" \
    --resource "$RES" --headers "$HDR" -o json > "$TMP/def.json"
fi

python scripts/06_semantic/tmdl_parts.py unpack "$TMP/def.json" "$OUT"
