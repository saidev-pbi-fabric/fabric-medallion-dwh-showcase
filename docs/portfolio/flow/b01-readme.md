# Flow step 1: fix the README from the reader test (Codex Terra)
Folder: this repo, branch feature/11-process-pages. Edit only the files this brief names. Do not commit, sign in, deploy or push. Deadline: 15 minutes.

Skill list (own skills, plugins, project skills):
- SKIP all agent-skills and plugins: Codex cannot load them.
- USE no skill: file drafting from repo files.

Test count: not applicable, prose only. No click check applies.

Rules (real project practice): build and review as a real project would. Plain words, sentences of 20 words or fewer, no em dashes, no employer or client names, no workspace or tenant ids, no emails, no local paths. Every number and fact must come from a file you opened; name that file in the answer. Say UNCONFIRMED where you cannot.

Edit README.md only. A first-time reader scored it 3 of 6. Fix these:
1. Open with the intended user and the business question: a sales manager at a (fictional) bike shop who wants to know which add-ons customers buy with a bike and whether first-time buyers come back (see apps/bundle-explorer-fabric/README.md).
2. Add 3 lines under Architecture: bronze is the raw copy, silver is cleaned data with course rules, gold is the star schema for reports. Then one text flow: source files, bronze, silver, gold, semantic model, report and app, in one line each of 10 words or fewer.
3. Link the dated good run and the forced-failure run with its alerts: docs/proofs/07_orchestration/README.md.
4. Add a section "Trace one number": total sales 29,356,250. Rule: docs/silver/silver_problems.md (sales amounts recalculated when missing, nonpositive or not equal to quantity times price). Check: docs/proofs/gold-first-run/README.md (sales amount mismatch 0, fact total 29,356,250). Model: docs/semantic/model-docs/model-overview.md (the same total). Link each.
5. Add a section "Human, AI and review": one human decision (docs/decisions.md, written in the next step), one AI contribution and one independent check, linking docs/process/how-we-used-claude-and-codex.md and docs/portfolio/ files only if they exist.
Keep the file under 600 words.
