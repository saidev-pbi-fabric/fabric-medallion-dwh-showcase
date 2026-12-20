# Codex brief: Step 1, gap read (read-only analysis, one output file)

Real project practice: do this as a real project would. Where the source simplifies, say so.
Never run bare `python` or an interactive program. Write ONLY the output file named below. Change nothing else.

## Inputs
- Requirements: `docs/report-build/reference/parked_skill_powerbi-design-review.md` (the parked design-review prompt). The full original prompt adds: do not assume business requirements when evidence is missing; prioritise actionable findings; three stages (pre-development, development, pre-deployment); output sections: overall assessment, critical, major, minor, items needing manual verification, recommended next actions, with file paths, page names and visual ids; deliverables also include example commands, a demo review, limits and better inputs, and a CI/CD integration note.
- Kurt Buhler (Data Goblins) skills, read-only, at `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/`:
  - `review-report/SKILL.md` and every file in `review-report/references/`
  - `pbi-report-design/SKILL.md` and every file in `pbi-report-design/references/`

## Task
Split the requirements into atomic lines (about 30 to 45). For each, decide: COVERED, PARTLY or GAP by Kurt's two skills. For COVERED and PARTLY give the evidence as `<skill>/<file>:<line>` plus a quote of 15 words or fewer. For PARTLY and GAP say in one line what is missing. Do not invent line numbers: open the file and count.

## Output
Write `docs/report-build/reference/gap_read_design_review.md` with:
1. A header: date, sources read (file list with line counts), method.
2. A table: # | requirement | verdict | evidence (file:line + short quote) | what is missing.
3. A summary: counts per verdict, then the GAP and PARTLY lines grouped into what the new thin skill must add (this is the build list for step 3).
4. Notes: anything in Kurt's skills that goes beyond the prompt and the new skill should reuse by path (for example the quality gate, anti-patterns, accessibility audit).

## Done when
- Every requirement line has a verdict.
- Every COVERED and PARTLY line has a real file:line that opens to the quoted text.
- The summary counts match the table.
