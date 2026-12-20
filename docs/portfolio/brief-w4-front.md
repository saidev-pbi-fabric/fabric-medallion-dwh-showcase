# Brief W4a: front-page docs for the repo (Codex Terra)

Folder: this repo, branch feature/11-process-pages. You write only these new files: README.md (repo root), docs/setup.md, docs/security.md, LICENSE, and docs/portfolio/readme-sources.md. You do not commit, sign in, deploy or touch any other file. Deadline: 20 minutes.

Skill list (own skills, plugins, project skills):
- SKIP all agent-skills and plugins: Codex cannot load them. The rules are inlined below.
- USE no skill: drafting from repo files.

Test count: not applicable, prose only. No click check applies.

Rules (real project practice): build and review as a real project would. Where the course simplifies, say so on the page.
Reader: a hiring manager or senior data engineer. They give the repo 5 minutes. The page must answer, in this order: what it is, why it matters, the result in numbers, one picture, how to read the repo.
Style: plain words, sentences of 20 words or fewer, no em dashes, no marketing words, no employer or client names, no workspace or tenant ids, no emails, no local paths. This is a learning project on public sample data (a bike shop sample): say so in README.md.

Files and contents:
1. README.md: the five parts above, plus "Known limits and next steps" (short, honest) and a map of the repo folders (one line each). Use the architecture picture docs/diagrams/architecture.png for the build pipeline and docs/diagrams/bundle-explorer-architecture.png for the app. Link, do not copy. State the numbers only if a file in the repo shows them. Facts you may use: layers bronze, silver, gold in a Fabric warehouse; one Data Factory pipeline with a daily schedule and pass or fail alerts; a semantic model with a 2-page Power BI report; a Fabric app that saves decisions to a SQL database; the process of building with Claude and Codex (link docs/process/how-we-used-claude-and-codex.md). Rows per layer, check counts and run results: take them from docs/proofs and docs/execution-plan.md, and only if you opened the file.
2. docs/setup.md: what a stranger needs to rebuild this: accounts and capacity, the config example file, order of the steps (from docs/execution-plan.md and the folder READMEs), the commands as written in the existing READMEs, and what a stranger cannot rebuild (private workspace items, sign-in, capacity). Mark any step you could not confirm from a file as UNCONFIRMED.
3. docs/security.md: who can see what. Sources: docs/semantic/model-docs/security-and-extensions.md, apps/bundle-explorer-fabric/README.md, docs/proofs/fabric-decisions. State what is real (sign-in, append-only decision rows, the database refuses a forged owner or role) and what is demo (roles picked on screen, not checked by sign-in).
4. LICENSE: MIT text. Holder line: "the repository owner". Year 2026.
5. docs/portfolio/readme-sources.md: a table `claim | number or fact | file path you opened`, one row for every number and checkable fact in README.md, setup.md and security.md. A claim with no file is not allowed in the pages.
Answer with a short list of files written and anything you marked UNCONFIRMED.
