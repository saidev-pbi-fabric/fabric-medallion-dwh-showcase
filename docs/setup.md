# Rebuild guide

This guide describes the recorded build, not an automated end-to-end installer.
The execution plan contains older unchecked items, so use the linked evidence for completed steps.

## What you need

- A Microsoft account with access to a Fabric workspace and capacity that supports the required items.
- Access to create a Lakehouse, Warehouse, pipeline, semantic model, report and Fabric app.
- Node.js and npm for the app. The Fabric app README lists supported Node.js releases.
- A copy of [config.example.json](../config.example.json) populated for your workspace and semantic model.

**UNCONFIRMED:** The repository does not establish a complete, tested stranger setup for permissions, capacity, or every configuration value.
The original workspace items, sign-in and capacity are private; a stranger must supply their own.
Never put real identifiers or secrets in the example file.

## Build in order

1. Create a Fabric workspace, landing Lakehouse and Warehouse with bronze, silver, gold and audit schemas.
   Follow [the execution plan](execution-plan.md).
2. Configure the source files and bronze tables and procedures in `sql/03_bronze/`.
   Follow the [pipeline build instructions](../fabric/pipelines/pl_dwh_full_load.README.md).
3. Create the silver tables and deploy the load and check procedures in `sql/04_silver/`.
   The [silver proof](proofs/silver-first-run/README.md) records the run order.
4. Create the gold tables and deploy the load and check procedures in `sql/05_gold/`.
   The [gold proof](proofs/gold-first-run/README.md) records the run order.
5. Build the full pipeline, refresh the semantic model and configure its schedule and failure alerts.
   The [orchestration proof](proofs/07_orchestration/README.md) describes the recorded setup and its limits.
6. Recreate the semantic model and report from `fabric/`.
   Consult the [model documentation](semantic/model-docs/index.md) and [report build plan](report-build/36_report_build_flow.md).
7. Build the app using the [Fabric app README](../apps/bundle-explorer-fabric/README.md).
   Configure its database and access for your own environment.

**UNCONFIRMED:** Exact deployment commands, permissions and configuration for a complete rebuild are not established here.
The pipeline build instructions describe the earlier bronze stage; use the orchestration proof for the later pipeline.

## App commands

Run these commands from the Fabric app folder, as documented in its README:

```sh
npm install
npm run dev
npm run typecheck
npm test
npm run build
npm run lint
npm run rayfin:up
```

The README describes `npm run rayfin:up` as provisioning or updating Fabric resources.
Sign-in and the target capacity remain your responsibility.
For the separate offline explorer, its [README](../apps/bundle-explorer/README.md) documents `npm ci`, `npm test`, `npm run build` and `npm run dev`.
