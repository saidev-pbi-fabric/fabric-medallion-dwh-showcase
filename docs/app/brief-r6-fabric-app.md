# Codex brief: Step 5/12, Fabric app code (Decision entity, data-client store, explorer inside the app)

Real project practice: build and review as a real project would. Where this simplifies a real project, say so in the handoff.
Model: gpt-6.1-terra. Touch only: apps/bundle-explorer-fabric/ (not rayfin/rayfin.yml except what is named below, not .agents, not node_modules by hand), docs/app/ (a handoff note r6-handoff.md). Read, never edit: apps/bundle-explorer/ (the locked local app, tag explorer-locked). No sign-in, no `rayfin up`, no `rayfin dev` (it creates remote items), no git commit, no push.

## Context
The project apps/bundle-explorer-fabric was scaffolded with the blankapp template and the `data-modeling` pack (data service on, dialect mssql). The in-project skill .agents/skills/rayfin/SKILL.md says: read the docs shipped in node_modules (@microsoft/rayfin-core, rayfin-guide data/permissions.md, data/graphql.md, known-limitations.md) before writing Rayfin code. Never answer Rayfin details from memory. Quote the doc page you used for each decorator, policy and client call in docs/app/r6-handoff.md.

## Goal
The locked local D3 explorer runs inside this app after Fabric sign-in, and its Decisions layer saves to the Fabric database through the Rayfin data client instead of browser storage.

## Part 1: Decision entity and policy (packages/data, packages/shared)
1. Replace the starter `Item` with entity `Decision` (rename file, schema array, shared contract, UniversalAppSchema). Every @text has an explicit max. Fields map the local record `{kind, payload, id, country, by, at, role}`:
   - `id` uuid (primary key)
   - `proposal_id` text max 64: the pin's key shared by its approve, reject and comment rows (the local numeric `id` is rebuilt from creation order in the client)
   - `kind` text max 16: pin, approve, reject, comment
   - `payload` text max 4000: JSON string for a pin, a plain one-line reason or comment otherwise
   - `country` text max 64, `by` text max 255, `role` text max 32, `at` date
   - `owner_id` text max 200: the signed-in user's id (`session.user.id`, same value as `claims.sub`)
2. Data policy with @role rules (read node_modules docs first):
   - create: only when `claims.sub` equals `owner_id` (so a forged owner is refused) AND the role rule holds: kind pin needs role Category Manager, kind approve or reject needs role Sales Lead, kind comment is open to the three roles.
   - read: all authenticated users (a reviewer must see the proposals of others).
   - update and delete: only the owner.
   If the policy language cannot express a rule (for example create checks on item fields), say so in the handoff with the doc quote, and choose the nearest enforceable rule. Note in the handoff that the role field is a picked persona and not a verified claim: this is a course simplification.
3. Tests first (vitest): a test that reads the compiled entity metadata or generated permission config and asserts the policies above, and that every text field has a max.

## Part 2: DecisionStore on the data client (packages/frontend)
1. Copy the explorer source (apps/bundle-explorer/src without the tests of modules you do not change, index.html body, data/snapshot.json, fonts and d3 dependencies) into packages/frontend/src/explorer/. Keep the D3 logic, the snapshot and the screen unchanged. Mount it from App.tsx behind the existing AuthGate. Keep the template's AuthGate, auth bootstrap and `assetAccess: protected` untouched. The explorer CSS must not break, and must not break the template shell.
2. `DecisionStore` keeps its meaning (`list()` and `add(role, change)`). The Rayfin implementation (new file, for example rayfin-store.ts): `load()` reads all Decision rows with `await getRayfinClient()` and paging (`executePaginated`, follow cursors) into a cache; `list()` returns the cache as the same Entry shape and ordering the local store gives (ids rebuilt from creation order); `add()` runs the same `allowed()` and `line()` checks, then `create`s the row with `owner_id` set from the session user, then refreshes the cache. `by` is the signed-in user's email (fall back to id). `at` is set in the client. Errors from the server (a refused role or owner) must reach the user as a clear one-line message, never a silent failure and never a fake success.
3. Where the interface must become async for add() or load(), change the drawer wiring minimally and keep the local `browserStore` and its tests working. The local app stays as it is.
4. Never use local storage or module memory as the database (template rule). The cache is a read cache only, reloaded after each write.
5. Escape all user text (no HTML injection). No secrets, workspace ids or tenant ids in any file.

## Done when
- Test count before (template only): run `npm test` first and quote it (baseline measured by Claude: 71 passed in 7 files). Test count after: all explorer tests that still apply plus new tests for the store (list order, id rebuild, role refusal, owner stamping with a fake client, server refusal surfaces as a message, paging over 100 rows) and the policy tests. 0 failed. Quote both counts.
- From the workspace root, in order, once each: `npm run typecheck`, `npm run build`, `npm run lint`, `npm test`. Quote each result line. Fix the cause of any failure, do not skip a gate.
- docs/app/r6-handoff.md: what you built, the doc pages used, every simplification, what you did not do, open risks.
- stdout ends with test count before and after, the four gate results, the files you changed, and what you did not do.

Skill list (use or skip, with reason):
- USE `rayfin-getting-started` (route to the in-project rayfin skill and docs; no memory answers).
- USE agent-skills `test-driven-development` (tests first).
- USE agent-skills `security-and-hardening` (owner rule, input limits, escaping, no secrets).
- SKIP `impeccable`, `emil-design-eng`, `signature-design-system`: the screen is locked, no restyle. SKIP all Fabric admin, Power BI, Jira, email, LinkedIn skills.
Rules: never run bare python or node; use npm scripts and script files. No em or en dashes in any file. Stop any process you start.
