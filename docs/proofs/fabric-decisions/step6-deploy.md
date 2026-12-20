# Step 6: private deploy (2026-12-19)

- Dry run (`rayfin up --dry-run`): target workspace resolved (the learning workspace), planned: create AppBackend item, apply runtime settings (auth on, data on), generate and apply the database config, build and deploy static content. No capacity change planned.
- Deploy (`rayfin up --item-name bundle-explorer-decisions`): runtime success, data success, staticHosting success; storage, connectors and functions disabled.
- Read back live with the Fabric items API: one new AppBackend and one new SQLDatabase, both named bundle-explorer-decisions.
- Hosting: assetAccess protected, Fabric sign-in required.
- Lesson: `rayfin up status` printed the SQL database of a different app in the workspace (inventory-by-bays-v2). The items API shows the right database. Do not trust the status line for the database name.
- Sharing: the workspace has 5 admin role assignments (1 group, 3 users, 1 service principal). All of them can open the app. No one else was added. Named-only sharing waits for Saidev's list of names.
