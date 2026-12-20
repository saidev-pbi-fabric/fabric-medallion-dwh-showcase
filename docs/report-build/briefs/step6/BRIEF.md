# Codex brief: Step 6, build the `powerbi-skill-router` skill (write ONLY inside ./powerbi-skill-router/ and ./RESULT.md)

Real project practice. Never run bare `python` or interactive programs. Plain words, no em dashes. Read-only access to every path below.

## Problem
The owner has many Power BI and Fabric skills and cannot remember what exists or when to use which. Build ONE starting-point skill that routes a Power BI task to the right skill(s).

## Inventory: read the `SKILL.md` frontmatter (name + description) of every skill below
- Own skills: `~/.claude/skills/*/SKILL.md` but only Power BI, Fabric report, semantic model, DAX, report check, design or docs skills (for example powerbi-design-review, pbi-report-check, pbi-build-loop, power-bi-pages, power-bi-docs, power-bi-diagnostics, new-report, document-powerbi-semantic-model, capacity-alert-triage, fabric-notebook, fabric-proposal). Open each to decide; skip unrelated ones.
- Kurt Buhler (Data Goblins) plugins: `~/.claude/plugins/cache/power-bi-agentic-development/*/*/skills/*/SKILL.md` (reports, tabular-editor, pbi-desktop). Use the newest version folder.
- Microsoft plugins: `~/.claude/plugins/cache/fabric-collection/*/*/skills/*/SKILL.md` (powerbi-authoring, fabric-authoring, fabric-consumption, fabric-operations). Only Power BI relevant ones in the main table; list Fabric-only ones in a short "Fabric, not Power BI" section.
- Reference files the router should also point to: `~/.claude/references/pbi-visual-rules.md` (90 design rules), `~/.claude/references/te-blog-index.md` (blog index), parked template package `docs/report-build/reference/parked_template_package.md`.

## Build
```
powerbi-skill-router/
  SKILL.md              (under 200 lines): what it does, how to route (task type -> skill), the invoke name to use (for plugin skills the form plugin:skill, for example `reports:pbi-report-design` or `powerbi-authoring:powerbi-report-cli`), the rule "prefer the more specific skill", and overlaps with which one wins.
  references/catalog.md  every included skill: invoke name | owner (own / Kurt / Microsoft) | one-line use | when NOT to use | path
  references/routing-tests.md  the 5 sample tasks below with the expected skill(s)
```
Frontmatter: `name: powerbi-skill-router`; description under 1024 chars, third person, what + when; triggers: "which Power BI skill", "what skill should I use", "Power BI skills list", "route this Power BI task", "I don't remember the skill for".

Sample tasks (put the expected answer in routing-tests.md and make the SKILL.md routing table give that answer):
1. "Review the design of my published report before go-live" -> powerbi-design-review (plus pbi-report-check for screenshots)
2. "Write DAX measures and fix relationships in the model" -> semantic-model authoring skill (Microsoft) or Tabular Editor skill; say which wins and why
3. "Create a new report page with cards and a line chart from PBIR files" -> the report build skill(s)
4. "Compare QA and PRD report pages after a deploy" -> pbi-report-check
5. "Set up Best Practice Analyzer rules for our model" -> tabular-editor:bpa-rules

## Done when
- Every Power BI skill found in the inventory appears in catalog.md exactly once (give the count found vs listed in RESULT.md).
- The 5 sample tasks route to the expected skill using only SKILL.md (state in RESULT.md, per task, the SKILL.md line that routes it).
- `python ~/.claude/skills/skill-creator-plus/scripts/validate_skill.py ./powerbi-skill-router` reports 0 errors (quote its last line in RESULT.md).
