# Codex brief: package the visual template catalog as a skill (write ONLY inside ./powerbi-template-catalog/ and ./RESULT.md)

Real project practice. Never run bare `python` or interactive programs. Plain words, no em dashes. Do not copy any of the template files themselves: the catalog holds links only.

## Input
`rows_final.json` in this folder: 58 rows with family, name, folder, picture, template_link, overview, use_line ("Use: ... | Not when: ... | Looks like: ..."). Source repo: https://github.com/data-goblin/powerbi-macguyver-toolbox by Kurt Buhler (Data Goblins). Its license is a custom NON-COMMERCIAL license: personal use and study allowed; commercial use, including use by for-profit organisations in their operations, needs his written permission; copies and derivatives must keep his notice and the same license terms; attribute the author. This is not legal advice.

## Build
```
powerbi-template-catalog/
  SKILL.md                 (under 150 lines)
  references/catalog.md    all 58 rows grouped by family (bar charts, KPI cards, line charts), overview rows first in each family; per row: name | Use | Not when | picture link | template link
  references/how-to-use-a-template.md   steps: pick from the catalog, show the picture to the owner, fetch the template folder only when a build needs it (do not store copies in a public repo), rebuild it in our own report files and change only fields and theme, keep Kurt's notice if a derivative stays near his files, check the license note first. Note that templates are in an older report layout and a build agent should read the visual settings and re-create them in the current PBIR layout.
```
SKILL.md: frontmatter `name: powerbi-template-catalog`; description under 1024 chars, third person, what and when; triggers "which visual template", "good visual for", "template for a bar chart / KPI card / line chart", "show me visual ideas". Body: when to use (choosing a visual at design time, showing options as pictures, finding a proven starting point for a build or a Fabric app design), a routing section "question -> template family and example names" built from the rows, the license note, and pointers to the two reference files. No scripts.

## Done when
- All 58 rows appear exactly once in catalog.md (count in RESULT.md).
- `python ~/.claude/skills/skill-creator-plus/scripts/validate_skill.py ./powerbi-template-catalog` reports 0 errors (quote its last line in RESULT.md).
- RESULT.md also lists, for each pass rule above, the file:line that meets it.
