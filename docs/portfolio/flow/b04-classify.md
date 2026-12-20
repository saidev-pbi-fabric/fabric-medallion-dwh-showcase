# Flow step 4: classify id-style strings and local paths (Codex Terra, read-only except one report file)
Folder: this repo, branch feature/11-process-pages. Edit only the files this brief names. Do not commit, sign in, deploy or push. Deadline: 15 minutes.

Skill list (own skills, plugins, project skills):
- SKIP all agent-skills and plugins: Codex cannot load them.
- USE no skill: file drafting from repo files.

Test count: not applicable, prose only. No click check applies.

Rules (real project practice): build and review as a real project would. Plain words, sentences of 20 words or fewer, no em dashes, no employer or client names, no workspace or tenant ids, no emails, no local paths. Every number and fact must come from a file you opened; name that file in the answer. Say UNCONFIRMED where you cannot.

Write only docs/portfolio/id-classification.md. Search the tracked files (git ls-files) for GUID-style strings and for local user paths (C: Users, OneDrive). For each FILE (not each line) give: category and the action.
Categories: (a) model or report internal ids such as lineageTag, schema URLs and package lock files: KEEP; (b) workspace, item, tenant, run or capacity ids in proofs, scripts, config or notes: REPLACE with a placeholder; (c) example or test values: KEEP; (d) local user paths: REPLACE with a relative path or <local path>.
Output a table: file | category | count | action | example of the pattern (shape only, never print the real value; write <GUID> in its place). Finish with totals per category. Then list files to move to a local-only folder because they are clutter (logs, old plans) with a reason each.
