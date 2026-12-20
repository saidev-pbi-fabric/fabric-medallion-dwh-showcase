# Deploy note: connector ids

`rayfin/rayfin.yml` holds placeholders for the model's workspace and item ids on purpose: the repo must not carry ids
(`scripts/ci/privacy_check.py` fails any added id line). Before the first deploy from a fresh clone:

1. `npx rayfin login`
2. `npx rayfin connector search "sm_dwh_sales" --type fabric-semanticmodel --all-workspaces --json` and read the ids.
3. `npx rayfin connector add --type fabric-semanticmodel --workspace-id <id> --item-id <id> --name sm_dwh_sales`. This writes the ids into rayfin.yml on your machine. Do not commit that change.
4. `npx rayfin up -n`, read the item name, then `npx rayfin up --json` and check `connectors: success`.

Every viewer needs access to the model (delegated sign-in). The app reads counts only and shows "Loading from the semantic model" while it loads.
