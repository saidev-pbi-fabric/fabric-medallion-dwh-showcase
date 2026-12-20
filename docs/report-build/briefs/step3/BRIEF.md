# Codex brief: Step 3, build the `powerbi-design-review` skill (write ONLY inside ./powerbi-design-review/)

Real project practice: build it as a real project would. Never run bare `python` or interactive programs. Plain words, no em dashes. Write only inside `./powerbi-design-review/` in this folder. Read-only access to the input paths below.

## Inputs (read them first)
- Requirements: `docs/report-build/reference/parked_skill_powerbi-design-review.md`
- Gap read (THE build list): `.../DataEngineering/docs/report-build/reference/gap_read_design_review.md` (section "Summary and build list for step 3" and "Reuse and project notes").
- Blog rules: `~/.claude/references/pbi-visual-rules.md` (90 rules, categories A to F).
- Kurt Buhler's skills (reuse BY PATH, never copy text): `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/pbi-report-design/` and `.../review-report/`. Note the version folder `26.40.9` changes on update: in the skill, tell the agent to glob `~/.claude/plugins/cache/power-bi-agentic-development/reports/*/skills/` and take the newest.
- Agreed output format (default, owner reviews later): see `mock_output.md` in this folder.

## What to build
```
powerbi-design-review/
  SKILL.md                      (under 250 lines)
  references/
    review-procedure.md         (stages, evidence intake, check order)
    checks-by-category.md       (A-E checks: each tagged SCRIPT, VISUAL or BUSINESS, with the source path to read)
    severity-rubric.md          (Critical / Major / Minor, with concrete tests)
    output-template.md          (the agreed format, with location fields; what to write when no visual id exists)
    ci-cd-notes.md              (how static checks could run in CI later; manual approval for VISUAL and BUSINESS items)
  examples/
    example-invocations.md      (5 example prompts and when to use each stage)
```

## Pass rules (a separate review checks each with file:line evidence)
1. SKILL.md frontmatter: `name: powerbi-design-review`; `description` under 1024 characters, third person, says WHAT it does and WHEN to use it (trigger phrases: "design review", "review my report design", "is this a good visual", "check the layout", "accessibility check for the report", "pre-deployment design check"), and that it is read-only.
2. Progressive disclosure: SKILL.md holds the workflow and points to each reference file with the moment to load it. No reference is more than one level deep.
3. Read-only: the skill never edits report, model or theme files. Fixes are proposals only.
4. Evidence honesty: every finding carries an evidence type (PBIR/PBIP file path and line, TMDL, screenshot, requirement text). The skill must never claim a visual check when only metadata was read; such items go to "Needs a look". Missing business context goes to "Ask the business". No assumption about audience or requirements without evidence.
5. Inputs: PBIP folder, PBIR files (pages/*/visuals/*/visual.json, report.json, page.json), TMDL when relevant, screenshots, requirements and audience notes. Say how to find page names and visual ids in PBIR.
6. Three stages: pre-development (requirements, mock-ups or HTML/picture designs, no report files yet), development, pre-deployment. Each stage lists which checks apply.
7. Five categories A to E exactly as in the requirements; each finding: category, severity, issue, evidence, why it matters, fix, location (file path, page name, visual id).
8. Output sections in this order: Overall assessment, Critical, Major, Minor, Needs a look, Ask the business, Next actions.
9. Sources: the review cites rules as `R<nn>` from pbi-visual-rules.md or Kurt's file path:line, and the research sites from the requirements (data-to-viz, ColorBrewer, Dashboard Design Patterns, Storytelling with Data, Dataviz Inspiration) only as guidance, not universal rules.
10. No new dependencies. No scripts required (a review uses Read, Grep and Glob).
11. Avoid generic advice and cosmetic preferences: each finding must name a concrete location and a concrete fix.

## Done when
- All files above exist; SKILL.md under 250 lines.
- `python ~/.claude/skills/skill-creator-plus/scripts/validate_skill.py ./powerbi-design-review` passes (run it by path; if it needs other args, read its help).
- Write `RESULT.md` in this folder: files made with line counts, the validator output, and a table of pass rules 1 to 11 with the file:line that meets each.
