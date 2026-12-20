# Work order 4: Codex brief template (brief for Codex, 2026-12-07)

Goal: write ONE reusable template that Claude fills in before every future Codex build brief in this repo (gold SQL, semantic model, pipeline). Write files only. Branch: feature/05-gold (already checked out). Do not commit. Touch only docs/templates/codex-brief-template.md.

Real project practice, not course shortcuts: where the course simplifies, the brief must say so and say what a real project does instead.

Read first (all in this repo):
1. docs/work-orders/wo-03-silver-sql-brief.md (the last brief; it lacked the design, which caused four fix rounds)
2. 08_learnings/2026-12-07.md (sections "Failures and mistakes", "Learnings", "Next time")
3. docs/silver/silver_problems.md (the Decisions table format)
4. PLAN.md section 7 and CLAUDE.md (project rules)

The template must have these sections, each with one short instruction line and a filled example line for gold:
1. Goal, branch, files allowed, "do not commit".
2. Real project practice line (fixed text, above).
3. Design summary: link to the agreed design sheet, plus the binding decisions with date and owner's words.
4. Read first: numbered list of repo files.
5. Files to write, numbered by run order, each with a header comment rule (what, prerequisites, how to run, expected output).
6. Design rules that past reviews caught: all or nothing transaction across the layer, append-only log, shared logic written once, no extra features beyond the brief, Fabric Warehouse T-SQL limits (no cursors, plain form when unsure, say so in the handoff).
7. Acceptance list: numbered criteria, each checkable by a reviewer without running SQL. One review round checks each criterion and gives a verdict per item.
8. Expected numbers: where they live, written before the first run.
9. Failure drill: one drill to run on a COPY, never on real data.
10. Handoff: at most 8 lines (files, doubts, criteria not met).
11. Fixed safety lines: never run bare python or node or an interactive program, never kill a process you did not start, no em dashes, no employer names.

Done when: the file exists, has all 11 sections, is under 120 lines, and plain English (short sentences).
Handoff: at most 8 lines.
Never run bare python or node or an interactive program. Never kill a process you did not start. No em dashes. No employer names.
