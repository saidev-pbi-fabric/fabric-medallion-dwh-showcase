# bundle-explorer-live-spike (throwaway test, not the real app)

What: a test copy of the Bundle and Return Explorer template that reads sm_dwh_sales live through the Rayfin
semantic model connector. It runs three aggregate DAX queries and shows counts only. Result: docs/notes/spike-live-model.md.

Only the files that differ from the template are kept here:
- src/App.tsx, src/spike/ (check logic and tests), src/queries/spike/ (the three DAX files).
- rayfin/rayfin.yml (workspace and item ids replaced by a placeholder; `rayfin connector add` writes the real ones)
  and rayfin/connectors/sm_dwh_sales/schema.ts.
- Template output not kept: src/hooks/use-semantic-model-query.ts, src/lib/connectors.ts, src/lib/semantic-model-errors.ts
  (made by `npm run pack:add -- connectors` and `npm run pack:add -- analytics`).

Rebuild: copy apps/bundle-explorer-fabric (without src/explorer), run both pack:add commands, copy these files over
(keep the template's rayfin.yml in place of the placeholder one), then run
`npx rayfin connector add --type fabric-semanticmodel --workspace-id <id> --item-id <id> --name sm_dwh_sales`
so the real ids are written, install the printed packages, then `npm test` and `npx rayfin up --item-name bundle-explorer-live-spike`.
Before the first deploy, empty rayfin/.deployments.json and rayfin/.env, or the deploy targets the real app.
