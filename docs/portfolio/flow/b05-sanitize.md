# Flow step 5: replace ids and local paths (Codex Terra)
Folder: this repo, branch feature/11-process-pages. Edit only the files that docs/portfolio/id-classification.md marks REPLACE. Do not commit, sign in, deploy or push. Deadline: 25 minutes.

Skill list (own skills, plugins, project skills):
- SKIP all agent-skills and plugins: Codex cannot load them.
- USE no skill: careful text replacement.

Test count: not applicable, text replacement. No click check applies.

Rules (real project practice): build and review as a real project would. No em dashes.
Read docs/portfolio/id-classification.md. For every file marked REPLACE: replace each workspace, item, tenant, run or capacity id with a short placeholder that keeps the meaning (<WORKSPACE_ID>, <ITEM_ID>, <RUN_ID>, <TENANT_ID>), and each local user path with a relative path or <local path>. Never touch files marked KEEP. Never change a script's logic: if a script needs the real value, make it read it from the config file or an environment variable that already exists, or leave the line and list it under NEEDS A HUMAN. Then write docs/portfolio/sanitize-report.md: per file, the count replaced, and a NEEDS A HUMAN list. Finish by running git diff --stat and quoting the totals. Run a search for GUID-style strings and local paths on the changed files and quote the remaining counts.
