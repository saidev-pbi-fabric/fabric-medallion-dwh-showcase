# Saving user records in a Fabric App

[docs] Yes. Enable Data, define a TypeScript entity and publish with `npx rayfin up`. Rayfin creates the schema and a typed API. [Rayfin](https://learn.microsoft.com/fabric/apps/rayfin-overview)  
[docs] For a test with independent SQL readback, use SQL database in Fabric on capacity. For a small Pro app, use built-in PostgreSQL up to 1 GB. [Licensing](https://learn.microsoft.com/fabric/apps/licensing) [SQL editor](https://learn.microsoft.com/fabric/apps/deploy-app)  
[docs] Save the signed-in user's subject with the row and enforce ownership in the data policy. [Models](https://learn.microsoft.com/fabric/apps/data-models) [Permissions](https://learn.microsoft.com/fabric/apps/data-permissions)

## 1. Which databases can hold app records?

[docs] The built-in Data service accepts two dialects. Choose before provisioning. [Data models](https://learn.microsoft.com/fabric/apps/data-models)

- [docs] Power BI Pro workspaces use PostgreSQL (`postgresql`) on Microsoft-managed capacity. Pro excludes Functions, file storage, anonymous data access and public sites. [Licensing](https://learn.microsoft.com/fabric/apps/licensing) [Dialects](https://learn.microsoft.com/fabric/apps/data-models)
- [docs] A Fabric licence plus paid or trial capacity supports the capacity route. The standard project uses SQL database in Fabric (`mssql`). Learn also documents Fabric HorizonDB (`postgresql`) with administrator preview opt-in. [Licensing](https://learn.microsoft.com/fabric/apps/licensing) [Project configuration](https://learn.microsoft.com/fabric/apps/project-structure) [Dialects](https://learn.microsoft.com/fabric/apps/data-models)
- [unknown] Learn gives no complete HorizonDB eligibility matrix by capacity or trial. Do not assume preview access from the licence alone.
- [docs] For existing data, warehouse and Fabric SQL database connectors support create, read, update and delete. Lakehouse SQL access is read-only. Semantic models support queries and Eventhouse supports saved queries and certain metadata commands. These connectors are separate from the built-in database. Pro explicitly supports the warehouse and SQL connectors. [Connectors](https://learn.microsoft.com/fabric/apps/connectors) [Pro dependencies](https://learn.microsoft.com/fabric/apps/licensing)

## 2. How do you create and configure it?

[docs] Portal route. Choose an eligible workspace, select **New item > App**, enter a name and select **Create**. Run the download command shown in the portal and open the project directory. [Portal tutorial](https://learn.microsoft.com/fabric/apps/create-app)

[docs] CLI route. With Node.js and npm installed, scaffold with `npm create @microsoft/rayfin@latest` or initialize an existing project with `npx rayfin init .`. In the default Universal App run `npm run pack:add -- data-modeling`. [CLI tutorial](https://learn.microsoft.com/fabric/apps/create-app-with-cli) [Data models](https://learn.microsoft.com/fabric/apps/data-models)

[docs] In `rayfin/rayfin.yml`, the SQL configuration under `services` is shown below. For PostgreSQL change the dialect to `postgresql`. [Project structure](https://learn.microsoft.com/fabric/apps/project-structure) [Dialect settings](https://learn.microsoft.com/fabric/apps/data-models)

```yaml
services:
  data:
    enabled: true
    dialect: mssql
    path: packages/data
    buildCommand: npm run build
```

[docs] Define classes with `@entity()` and fields such as `@uuid()` and `@text()` in `packages/data/src/`. Register them in `packages/data/src/index.ts` and maintain the client contract in `packages/shared/src/index.ts`. Flat templates use `rayfin/data/schema.ts`. [Data models](https://learn.microsoft.com/fabric/apps/data-models)

[docs] Run `npx rayfin login`, check the target with `npx rayfin up --dry-run`, then run `npx rayfin up` to provision services and apply the generated schema. Verify with `npx rayfin up status`. For later schema-only updates use `npx rayfin up db apply`. The CLI blocks destructive changes by default. Portal schema edits can be overwritten. [Deployment](https://learn.microsoft.com/fabric/apps/deploy-app) [Schema verification](https://learn.microsoft.com/fabric/apps/apply-schema-changes)

[docs] The published definition includes `data/dab-config.json`. Switching engines creates another database and preserves the old one. Moving rows requires separate work. [Lifecycle management](https://learn.microsoft.com/fabric/apps/fabric-apps-lifecycle-management)

[unknown] The schema guide gives no required hand-written migration filename or automatic cross-engine data migration procedure.

## 3. How does code insert and list records?

[docs] Reuse `await getRayfinClient()` in the Universal App. A manual setup uses `RayfinClient.create()` with `browserSession({ storage: true })` and `dataService<UniversalAppSchema>()`. The shared schema types the client. The same client carries the signed-in session on data calls. [Client setup and operations](https://learn.microsoft.com/fabric/apps/read-write-data-graphql)

[docs] This combines Learn's standalone insert and shortest list query for a registered `Note`. The only change to the insert is replacing its literal owner with the signed-in user's `id` after checking that the session has a user. [Create and read](https://learn.microsoft.com/fabric/apps/read-write-data-graphql) [Session](https://learn.microsoft.com/fabric/apps/fabric-authentication) [User properties](https://learn.microsoft.com/javascript/api/@microsoft/rayfin-auth/user?view=fabric-apps-sdk-javascript-latest)

```typescript
const newNote = await client.data.Note.create({
  title: 'Meeting notes',
  content: 'Discussion points from the team sync',
  isPinned: false,
  isArchived: false,
  createdAt: new Date(),
  updatedAt: new Date(),
  user_id: session.user.id,
});
const notes = await client.data.Note.select(['id', 'title']).execute();
```

[docs] Match the model to the sample fields. The insert returns the key and supported inputs. Read the stored row with `findById()`. A list returns one page, default 100 rows. Use `executePaginated()` and follow cursors for larger sets. [GraphQL data client](https://learn.microsoft.com/fabric/apps/read-write-data-graphql)

[docs] When Functions are available, `ctx.getDataClient()` preserves caller permissions. Raw `ctx.sql` runs as the app database identity on `mssql` only and bypasses entity policies. The function must authorize each operation itself. [Functions](https://learn.microsoft.com/fabric/apps/functions)

## 4. Who saved the row and who can change it?

[docs] Deployed apps use Fabric brokered Microsoft Entra SSO. `await ensureSignedInWithFabric(client.auth, fabricOptions)` returns a session. Check `session.isAuthenticated` and `session.user`. The user exposes `id`, `email` and optional `role`. [SSO](https://learn.microsoft.com/fabric/apps/fabric-authentication) [User interface](https://learn.microsoft.com/javascript/api/@microsoft/rayfin-auth/user?view=fabric-apps-sdk-javascript-latest)

[docs] Use a bounded owner field such as `@text({ max: 255 }) user_id!: string;`. Learn uses the subject claim for ownership. Its example below limits authenticated access to matching rows. Restrict the action list for roles that need fewer rights. [Owner field](https://learn.microsoft.com/fabric/apps/data-models) [Example](https://learn.microsoft.com/fabric/apps/overview) [Role policies](https://learn.microsoft.com/fabric/apps/data-permissions)

```typescript
@role('authenticated', '*', {
  policy: (claims, item) => claims.sub.eq(item.user_id),
})
```

[docs] Policies support built-in and custom roles, action lists and row predicates. Available claims include `claims.sub`, `claims.email` and `claims.role` when supplied. [Permissions](https://learn.microsoft.com/fabric/apps/data-permissions)

[unknown] The cited user interface gives no display name or group list. Confirm how groups map to roles and test that the saved user key matches the policy subject. Do not assume it equals an Entra object identifier.

## 5. What permissions, capacity and costs apply?

[docs] The CLI tutorial lists Contributor, Member or Admin. The portal tutorial names Contributor or Admin. Deploying and changing schema require app **Edit (Write)**. Granting **Reshare** requires workspace Admin. [CLI prerequisites](https://learn.microsoft.com/fabric/apps/create-app-with-cli) [Portal](https://learn.microsoft.com/fabric/apps/create-app) [App permissions](https://learn.microsoft.com/fabric/apps/overview)

[docs] Free alone cannot create apps. Use Pro, including eligible Microsoft 365 E5 entitlements, or a Fabric licence with F, active trial or Fabric-enabled Premium P capacity. For Pro, have an administrator check the separate **PostgreSQL database (preview)** setting for the deployer. The models guide names **Fabric HorizonDB Public Preview** for PostgreSQL. [Licensing](https://learn.microsoft.com/fabric/apps/licensing) [Deployment prerequisites](https://learn.microsoft.com/fabric/apps/deploy-app) [Models](https://learn.microsoft.com/fabric/apps/data-models)

[docs] Same-tenant consumers need Fabric Free or Power BI Pro and **Run and interact (Read and execute)**. They need no personal capacity or F64 minimum for the app itself. Delegated dependencies can require separate permissions and licences. [Licensing](https://learn.microsoft.com/fabric/apps/licensing) [Access](https://learn.microsoft.com/fabric/apps/overview)

[docs] On capacity, GraphQL costs 10 CUs per hour of request and response processing. SQL compute is additional, with 1 CU equivalent to 0.383 vCores. Allocated SQL storage includes indexes and logs. Hosting and Functions can add charges. Check the Capacity Metrics app by operation. [Pricing](https://learn.microsoft.com/fabric/apps/pricing)

[docs] The general SQL database ceiling is 4 TB. General Fabric capacity throttling depends on future capacity consumed. Above 10 minutes new interactive work waits 20 seconds, above 60 minutes it is rejected, and above 24 hours all new work is rejected. [SQL limits](https://learn.microsoft.com/fabric/database/sql/limitations) [Capacity policy](https://learn.microsoft.com/fabric/enterprise/throttling)

[unknown] Those general limits give no guaranteed app quota, per-app request rate or fixed cost per save.

## 6. How do you verify a save?

[docs] For `mssql`, open the deployed app's **SQL Database** link and run a read query in the Fabric SQL query editor. Database **ReadData** grants broad read access. SQL access controls can scope permissions more narrowly. [Deployment details](https://learn.microsoft.com/fabric/apps/deploy-app) [Database permissions](https://learn.microsoft.com/fabric/database/sql/share-sql-manage-permission)

[docs] The SQL analytics endpoint has a separate connection string and permissions. Copy its SQL connection string from the workspace menu or Settings for SQL Server Management Studio. [Endpoint](https://learn.microsoft.com/fabric/database/sql/sql-analytics-endpoint) [Permissions](https://learn.microsoft.com/fabric/database/sql/share-sql-manage-permission)

[docs] For either dialect, read again through the signed-in data client to check what that user can see. Microsoft recommends authenticated Playwright tests and negative access tests with dedicated users in an isolated test tenant. A service principal cannot act as an app user for these tests. [Data client](https://learn.microsoft.com/fabric/apps/read-write-data-graphql) [Lifecycle testing](https://learn.microsoft.com/fabric/apps/fabric-apps-lifecycle-management)

[unknown] The SQL editor instructions do not establish an independent PostgreSQL read path for a Pro app. An SDK read checks the app path only.

## 7. Can access be private and how do you remove the test?

[docs] Yes, with controlled workspace membership. Set `services.staticHosting.assetAccess` to `protected`, require Fabric SSO, deploy with `npx rayfin up` and use **Share** to select named people. Review related items and permissions. All workspace members receive run access by default, so a named share alone cannot exclude them. [Configuration](https://learn.microsoft.com/fabric/apps/project-structure) [Deploy](https://learn.microsoft.com/fabric/apps/deploy-app) [Share](https://learn.microsoft.com/fabric/apps/share-app) [Default access](https://learn.microsoft.com/fabric/apps/overview)

[docs] Use the data client's `delete()` with the saved primary key to remove a test row under an authorized session. Fabric's generic Delete Item API covers supported types only. [Row deletion](https://learn.microsoft.com/fabric/apps/read-write-data-graphql) [Delete Item](https://learn.microsoft.com/rest/api/fabric/core/items/delete-item)

[unknown] The [item support table](https://learn.microsoft.com/rest/api/fabric/articles/item-management/item-management-overview) and [Rayfin CLI reference](https://learn.microsoft.com/fabric/apps/cli-reference) do not confirm a Fabric App teardown command or whether deletion removes each child database. Verify removal separately before relying on automatic cleanup.

## 8. Can tests use a local database?

[docs] In the scaffold, `npm run dev` runs `rayfin dev`. The frontend and enabled functions run locally against a provisioned or reused Fabric backend. The CLI lists `--provider <fabric>` and `--skip-db-apply` to skip automatic database configuration. [Development](https://learn.microsoft.com/fabric/apps/rayfin-overview) [CLI](https://learn.microsoft.com/fabric/apps/cli-reference)

[unknown] The [Functions guide](https://learn.microsoft.com/fabric/apps/functions) mentions Docker and the [data guide](https://learn.microsoft.com/fabric/apps/read-write-data-graphql) mentions local authentication. Neither gives a verified offline database setup for this workflow. Treat development writes as remote.

## Proposed automated test flow

1. [docs] Create a separate capacity-backed test app using the CLI route in section 2. Enable Data, choose `mssql` and register the entity and shared contract. [Setup](https://learn.microsoft.com/fabric/apps/create-app-with-cli) [Models](https://learn.microsoft.com/fabric/apps/data-models)
2. [inferred] Configure three dedicated users with example roles Author, Reviewer and Reader. Allow Author and Reviewer to create, read and delete their own rows. Give Reader read access only to an agreed fixture. Verify assignments before testing.
3. [docs] Start local development with `npm run dev`. For the hosted pass, publish to the test target with `npx rayfin up` and check `npx rayfin up status`. [Development](https://learn.microsoft.com/fabric/apps/rayfin-overview) [Deployment](https://learn.microsoft.com/fabric/apps/deploy-app)
4. [inferred] Run the same Playwright suite against the local frontend and the hosted URL. Give each pass a fresh run marker and each user an isolated browser session. Confirm the signed-in account before each action.
5. [inferred] Submit one marked note per role. Expect two successes and a Reader denial. Capture returned keys. Attempt another insert with a forged owner and a cross-owner read and update. Expect no unauthorized changes or disclosure.
6. [inferred] In a separate read-only database connection, query the actual generated table by run marker using a parameterized query. Compare the stored keys, owner, title, content, flags and timestamps with the expected values. Require exactly two rows per pass, one per allowed owner, zero for Reader and zero forged rows. Check that the rejected update changed nothing.
7. [inferred] Reopen each session and list visible rows. Compare with the policy, including Reader's fixture. Fail on missing, duplicate or unexpected rows, even when the UI reported success.
8. [inferred] In cleanup after success or failure, delete only this run's records as authorized owners. Recheck the marker for zero rows. Report leftovers. Revoke test-only shares and have the workspace administrator verify removal of disposable items and child resources using a confirmed procedure.

## Unknowns

1. [unknown] Which capacities and trials allow HorizonDB, and which preview switches apply? Ask the Fabric administrator to check eligibility and both setting names.
2. [unknown] How are display names, group memberships and custom roles mapped, and does the session key match the policy subject? Ask the identity administrator and verify with dedicated accounts.
3. [unknown] What app-specific quotas, throttles and actual costs apply? Ask Fabric support and measure a controlled workload with the capacity administrator.
4. [unknown] Can an independent test query the Pro PostgreSQL database directly? Ask Fabric support for the supported connection and permission model.
5. [unknown] How is the app removed, and which child items survive? Ask the workspace administrator and Fabric support to verify teardown and retention.
6. [unknown] Is there a supported offline database and a versioned migration-file workflow? Ask the Rayfin maintainers for current CLI instructions.
7. [unknown] Where are the awesome-rayfin templates for this checkout? The repository maintainer can confirm their location.

## Skills on hand

Local inventory only. Use and skip refer to this research task.

- **research**. Use for primary-source checks and tagged findings.
- **humanizer**. Use for plain wording and review of the note.
- **Microsoft Learn MCP**. Use to search and fetch the product and SDK references.
- **fabric-authoring, fabric-consumption and fabric-operations**. Skip live Fabric work. Each installed plugin includes **sqldb-cli**, also present in the Fabric skills collection, for later SQL database checks.
- **databasehub-cli**. Skip database inventory and health checks until a test database exists.
- **e2e-fabric-cost-estimation**. Skip workload estimates because there is no measured workload.
- **fabric-conductor**. Skip orchestration of build and verification steps during research.
- **baraa-test-data**. Skip generating fixtures until the entity and expected outcomes are agreed.
- **agent-skills**. Skip implementation tools. **test-driven-development** guides test-first changes, **browser-testing-with-devtools** inspects browser behavior and **ci-cd-and-automation** helps automate repeat runs.
- **built-in-browser** and **chrome-browser**. Skip interactive browser inspection because no app is being exercised.
- **playwright-cli**, **playwright-component-testing** and **playwright-trace**. Skip browser automation, component tests and trace inspection. These are nested dependency files, with no standalone installation verified.
- **qa** and **code-review**. Skip issue filing and change review because this task has no app implementation.
- **signature-design-system** and **shadcn**. Skip styling and UI component work. The agent skills folder contains no dedicated Rayfin skill.
- [docs] **Rayfin plugin**. Skip scaffolding and installation. Microsoft describes a development plugin for multiple coding agents. [Rayfin tooling](https://learn.microsoft.com/fabric/apps/rayfin-overview)
- [unknown] No dedicated Rayfin plugin was found in the searched local plugin caches. The requested `scratch/inspiration` folder is absent, so individual **awesome-rayfin** templates could not be inspected or recommended.
