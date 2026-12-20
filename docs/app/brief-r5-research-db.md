# Codex brief: research, how a Fabric App saves user records in a database (read-only)

Real project practice: research as a real project would; primary sources only. Say in the handoff what you simplified.
Read-only research. Write only: docs/notes/fabric-app-database-research.md (create the folder if missing). No Fabric changes, no sign-in, no create, no deploy, no commit, no push. Do not edit any other file.

## Sources
Use only Microsoft Learn (use the Microsoft Learn MCP tools; start from https://learn.microsoft.com/fabric/apps/rayfin-overview and the Fabric apps section) and other official Microsoft pages. A blog or third-party page is not a source. Follow each claim to the page that owns it.

## Questions to answer
1. Which database types can a Fabric App (Rayfin) use to save app data (PostgreSQL, SQL database in Fabric, other)? Which plan or licence allows which?
2. How is the database created and configured: CLI commands, portal steps, config files, schema or migration files? Quote the exact command names and file names from the docs.
3. How does the app code read and write it: SDK calls, data client, generated types, functions. Give the smallest documented example for "insert a record" and "list records".
4. How does the signed-in user identity (name, id, role or group) reach the code, so each record can store who saved it? Can row-level rules limit what a role may do?
5. Permissions and capacity: what permission, workspace role, capacity or licence does a developer need to create it, and what do end users need to use it? Cost and limits (storage, capacity units, throttles).
6. How to test that a saved record lands in the database: how to read the rows back (SQL endpoint, portal, CLI, query tool), and how to run a repeatable automated test locally and against the deployed app.
7. Deployment: can the app be private to named people only? How is it deployed and removed (so a test can be cleaned up)?
8. Local development: is there a local emulator or local database for tests before deploying?

## Output format (docs/notes/fabric-app-database-research.md)
- Short answer first (5 lines max): can a Fabric App save user records in a database, and the simplest documented route.
- One section per question. Every fact starts with a tag: [docs] with the Learn URL, or [unknown]. Never state a command or SDK name you did not see in a Learn page.
- A section "Proposed automated test flow" (numbered steps): create, configure, write test record as each of three roles, read back from the database, assert counts and fields, clean up. Mark each step [docs] or [inferred].
- A section "Unknowns" as numbered questions with who or what can answer each.
- A section "Skills on hand": list the skills, plugins and templates on this machine that help build or test Fabric Apps. Search read-only in the skill folders under the home directory (`.claude/skills`, `.claude/skills-for-fabric`, installed plugins, `.agents/skills`) and in the repo folder scratch/inspiration (awesome-rayfin templates). For each: name, what it does in one line, use or skip for this task and why. Do not install anything.
- No em or en dashes. No absolute paths, workspace names, IDs or tenant names in the file.

Skill list: USE `research` style (primary sources, tagged claims); SKIP all build, UI, Jira, email and LinkedIn skills (research only).
Rules: never run bare python or node; if you need a script, write a file and run it by path. Read-only.
Done when: the file exists with every section above; each of the 8 questions has at least one [docs] fact or an [unknown] with a reason; stdout ends with the short answer and the list of unknowns.
