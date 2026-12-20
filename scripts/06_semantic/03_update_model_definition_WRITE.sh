#!/usr/bin/env bash
# 03_update_model_definition_WRITE.sh
# What:     Uploads the repo TMDL in fabric/sm_dwh_sales.SemanticModel to the
#           Fabric model sm_dwh_sales (updateDefinition replaces the whole
#           definition), waits for the operation to succeed, then starts one
#           refresh (Direct Lake framing) and waits for THAT refresh by its id.
#           Exits non-zero on any failure or timeout, so a test run after it
#           never checks an old definition by mistake.
# Needs:    Azure CLI signed in; python on PATH. Target: the learning
#           workspace only (ids below, see REFERENCES.md).
# Run:      bash scripts/06_semantic/03_update_model_definition_WRITE.sh
# Expected: "update: Succeeded", then "refresh <id>: Completed". Exit 0.
set -euo pipefail
WS="<WORKSPACE_ID>"
SM="<MODEL_ID>"
SRC="fabric/sm_dwh_sales.SemanticModel"
FAB="https://api.fabric.microsoft.com"
PBI="https://analysis.windows.net/powerbi/api"
PBIURL="https://api.powerbi.com/v1.0/myorg/groups/$WS/datasets/$SM"
HDR="x-ms-fabric-skill=semantic-model-authoring"
BODY="$(mktemp)"
LOG="$(mktemp)"

# 0. Confirm the target is the expected model before replacing anything.
NAME=$(az rest --method get --url "$FAB/v1/workspaces/$WS/semanticModels/$SM" --resource "$FAB" \
  --headers "$HDR" --query displayName -o tsv)
[ "$NAME" = "sm_dwh_sales" ] || { echo "target check failed: got '$NAME'"; exit 1; }

python scripts/06_semantic/tmdl_parts.py pack "$SRC" "$BODY" > /dev/null

# 1. Upload. Keep the exit status; a failed POST stops the script.
if ! az rest --method post --url "$FAB/v1/workspaces/$WS/semanticModels/$SM/updateDefinition" \
  --resource "$FAB" --headers "Content-Type=application/json" "$HDR" --body "@$BODY" --verbose > "$LOG" 2>&1; then
  grep -E "Response status|error|message" "$LOG" | head -20
  echo "update: POST failed"; exit 1
fi
STATUS=$(grep -oE "Response status: [0-9]+" "$LOG" | tail -1 | grep -oE "[0-9]+")
if [ "$STATUS" = "202" ]; then
  LOC=$(grep -oE "'Location': '[^']+'" "$LOG" | sed "s/'Location': '//; s/'$//")
  ST=""
  for i in $(seq 1 60); do
    RES=$(az rest --method get --url "$LOC" --resource "$FAB" --headers "$HDR" -o json)
    ST=$(echo "$RES" | python -c "import json,sys; print(json.load(sys.stdin)['status'])")
    [ "$ST" = "Succeeded" ] && break
    [ "$ST" = "Failed" ] && { echo "$RES"; echo "update: Failed"; exit 1; }
    sleep 3
  done
  [ "$ST" = "Succeeded" ] || { echo "update: timed out (last status $ST)"; exit 1; }
elif [ "$STATUS" != "200" ]; then
  echo "update: unexpected status $STATUS"; exit 1
fi
echo "update: Succeeded"

# 2. Refresh and wait for this refresh by its request id.
az rest --method post --url "$PBIURL/refreshes" --resource "$PBI" \
  --headers "Content-Type=application/json" --body '{"type":"full"}' --verbose > "$LOG" 2>&1 \
  || { grep -E "Response status|error" "$LOG"; echo "refresh: POST failed"; exit 1; }
RID=$(grep -oiE "'RequestId': '[^']+'" "$LOG" | head -1 | sed -E "s/'RequestId': '//I; s/'$//")
[ -n "$RID" ] || { echo "refresh: no request id returned"; exit 1; }
ST=""
for i in $(seq 1 60); do
  ST=$(az rest --method get --url "$PBIURL/refreshes?\$top=10" --resource "$PBI" \
    --query "value[?requestId=='$RID'].status | [0]" -o tsv)
  [ "$ST" = "Completed" ] && { echo "refresh $RID: Completed"; exit 0; }
  if [ "$ST" = "Failed" ] || [ "$ST" = "Cancelled" ] || [ "$ST" = "Disabled" ]; then
    az rest --method get --url "$PBIURL/refreshes?\$top=10" --resource "$PBI" \
      --query "value[?requestId=='$RID']" -o json
    echo "refresh $RID: $ST"; exit 1
  fi
  sleep 3
done
echo "refresh $RID: timed out (last status '$ST')"; exit 1
