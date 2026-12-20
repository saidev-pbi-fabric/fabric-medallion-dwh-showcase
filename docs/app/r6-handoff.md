# Step 5 handoff

The Fabric app now has a Decision entity and a copied explorer mounted behind the existing AuthGate. The decision adapter reads pages into a cache, writes through the Rayfin client, stamps the authenticated user, and reloads after a write. The original local app was not edited. The retained browser store is used only by its tests, not by the Fabric app.

The simplest design was to keep the existing explorer and its decision rules, instead of rebuilding the screen in React. The explorer shell is static markup and its stylesheet is scoped to the explorer. The data adapter maps a stable proposal key to the local event numbering. Its timestamp is supplied by the client.

## Installed Rayfin documentation

These are the version-matched documents in this app's node_modules:

- `@microsoft/rayfin-core/assets/docs/decorators.md`: `@entity()` "Marks a class as a DAB entity"; `@uuid()` is a "UUID identifier"; `@text()` is "Variable-length text"; and `@date()` is "ISO-8601 date/time".
- `@microsoft/rayfin-guide/assets/docs/known-limitations.md`: "Use `@text({ max: N })` on all string fields to avoid this." The preceding text explains the MSSQL metadata failure with unbounded text.
- `@microsoft/rayfin-guide/assets/docs/data/permissions.md`: "Apply different rules per action by using multiple `@role` decorators with single actions" and "Combine expressions with `.and()` and `.or()`". The page also says the frontend `session.user.id` is the caller subject evaluated as `claims.sub`.
- `@microsoft/rayfin-core/assets/docs/permissions.md`: "Policies validate access but do not populate owner fields." The create call supplies the owner from the session.
- `@microsoft/rayfin-guide/assets/docs/data/graphql.md`: "The GraphQL fluent client is available as `client.data.<Entity>`"; "Use `create` to insert a record"; and "Fetch every record" by repeating pagination until `hasNextPage` is false. The adapter uses `select`, `orderBy`, `first`, `after`, and `executePaginated` for this purpose.
- `@microsoft/rayfin-data/assets/docs/index.md` lists the fluent `select`, `orderBy`, `first`, and `after` query operations.

The metadata test checks that the create expression includes owner, kind, and persona conditions, that read is unrestricted for authenticated users, that update and delete use the owner policy, and that text limits are present. This is a local metadata check, not a live authorization test. The picked persona is not a verified claim. A user can pick a different persona; the policy only verifies that the submitted persona and action match. This is a course simplification and is not production role authorization.

## Validation

Baseline: 7 test files passed, 71 tests passed. Final: 15 test files passed, 118 tests passed. The final sequence passed: `npm run typecheck` (`tsc -b`), `npm run build` (`built in 341ms`, with a chunk size warning), `npm run lint` (`eslint .`), and `npm test` (15 files, 118 tests). The first typecheck and test attempts failed and were fixed before the final sequence. The final sequence was repeated after subsequent fixes and tests.

The remote store tests cover paging over 100 records, numeric id rebuild, client role refusal, owner stamping, server rejection, and a rejection displayed in the editor. They use fake clients and do not prove server enforcement or interoperability. The requested test-driven-development and security-and-hardening skills were not available in the installed skill locations. Their goals were applied directly. The Rayfin getting-started skill and in-project guidance were read. The visual design skills were skipped because the screen is locked.

## Open risks and work not done

No sign-in, remote deployment, schema application, live persistence check, or Edge visual check was performed. The live service must verify the compiled create, read, update, and delete policy behavior, paging, rendering at 1366 pixels, and persistence after reload. A timestamp supplied by each browser is not a trustworthy creation sequence: clock skew and equal timestamps can reorder events, including a review before its pin. Concurrent reviewers can also submit conflicting decisions because the local review check is not an atomic server rule. A production design needs a server-controlled ordering and an atomic review constraint. The app currently reports an error if it reads an event before its pin.

The cache is refreshed after each write, but it is not a live subscription and can become stale when another user changes decisions. If a write succeeds but refresh fails, the editor reports that the decision was saved and asks for a reload. Initial load errors require a page reload. The build warns that a minified chunk exceeds 500 kB. Real organizational role authorization, server-side input validation beyond the declared schema, conflict handling, browser compatibility, and accessibility need live review. No git commit or push was made.
