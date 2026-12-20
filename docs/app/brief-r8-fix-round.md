# Codex brief: Step 8/12, one fix round after the persona review and the code review

Real project practice: build and review as a real project would. Where this simplifies a real project, say so in the handoff.
Model: gpt-6.1-terra. Touch only: apps/bundle-explorer-fabric/packages/frontend/src/explorer/ (shell.html, drawer.ts, rayfin-store.ts, their spec files), apps/bundle-explorer-fabric/e2e/save-three-roles.mjs, scripts/fabric_app/sql_readback_readonly.py, docs/app/r8-handoff.md. No sign-in, no `rayfin up`, no Fabric calls, no commit, no push. Do not edit apps/bundle-explorer (locked local app).
Inputs: docs/app/r7-persona-review-fabric.md and the code review notes below.

## Fixes (all small, tests first for the code ones)
1. Persona review problem 1: the "Viewing as" picker is a demo role. Label it "Viewing as (demo role)" and show saved lines as "<signed-in user> (self-selected role: Sales Lead)" or similar short plain wording. Keep the evidence line readable.
2. Problem 2: in the pin and comment editor add one line near Save: "Saved to the app's Fabric database. Everyone signed in to this app can see it."
3. Problem 3: add one line in the editor: "Saved entries cannot be edited or deleted. Check your text first. Add a comment to explain a correction."
4. Lower item 1: empty Decisions columns show "None yet" (no blank gap). Keep counts as they are.
5. Code review P2 (rayfin-store.ts): an invalid `at` date or a pin payload that is JSON but not the expected shape (needs string action, string expected, an evidence object with country) must be skipped like other bad rows, never throw. Two tests.
6. Code review P2 (e2e/save-three-roles.mjs): do not swallow the pin-save timeout. Let it throw. Print SAVED only after the editor closed.
7. Code review P1 (sql_readback_readonly.py): reject any query with a semicolon or a second statement, and keep it SELECT only. Add a header note that the real guard is a read-only database identity.
Do NOT do: search, filter, refresh button, failure-message redesign (parked as medium effort, listed in the handoff as next).

## Done when
- Test count before: 120 passed (15 files). Test count after: at least 123 passed, 0 failed. Quote both.
- From apps/bundle-explorer-fabric, once each in order: `npm run typecheck`, `npm run build`, `npm run lint`, `npm test`. Quote each result.
- docs/app/r8-handoff.md: each fix, what you skipped and why, what is next.
- stdout ends with test counts, gate results, files changed, what you did not do.

Skill list (use or skip, with reason):
- USE `test-driven-development` (tests first for fixes 5 and the label text where a test exists).
- USE `security-and-hardening` (bad rows from other users, read-only guard).
- SKIP all Fabric admin, Power BI, Jira, email, LinkedIn, design skills (labels only, no restyle).
Rules: never run bare python or node. No em or en dashes in any file. Stop any process you start.
