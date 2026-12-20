# Step 3: read-only Fabric checks (2026-12-19)

Tags: [live] read today with the signed-in account. [inferred] concluded from live facts.

- [live] Tenant settings admin API call returned HTTP 403. The account is not a Fabric admin, so the three switches cannot be read directly.
- [live] The learning workspace has a capacity assigned (assignment completed, region North Central US).
- [live] The workspace already holds 2 apps with their own SQL databases (AppBackend plus SQLDatabase items, made earlier by Saidev) and 1 more app backend.
- [inferred] Fabric Apps and SQL database in Fabric are therefore enabled for this account on this capacity. The semantic model query setting is not needed: the app saves to its own SQL database and does not query a model.

## Decision
Database type: SQL database in Fabric on capacity, dialect `mssql`. Reason: rows can be read back with an independent SQL query. Pro PostgreSQL has no independent read path (research note, section 6).
Assumption that would change the pick: if `rayfin up` is refused for the SQL database, fall back to `postgresql` and read rows through the data client only.
