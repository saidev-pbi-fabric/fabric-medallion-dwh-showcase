# Decision log

## Physical gold tables

- Date: 2026-11-30.
- Question: Should gold use physical tables or views?
- Options compared: Physical tables and views.
- Choice: Use physical tables.
- Reason: Tables offer fast reads, a fixed snapshot per run, and support Direct Lake.
- What would change it: UNCONFIRMED.
- Source file: gold_design.md, sections 2 and 7.

## Codex model

- Date: 2026-12-19.
- Question: Which model should handle Codex work?
- Options compared: Terra for all Codex work, or Astra after a hard step fails.
- Choice: Use Terra for all Codex work.
- Reason: Terra costs less and is capable enough.
- What would change it: Terra fails a hard step after fix rounds. The project owner must be told first.
- Source file: PLAN-fabric-decisions.md, opening lines.

## App data source

- Date: 2026-12-20.
- Question: Should the app read the semantic model live or use a refreshed file?
- Options compared: Query the model live, or refresh a saved file.
- Choice: Load data from the model once when the app opens, then filter in memory.
- Reason: The live model offers one source of truth and matches the original idea.
- What would change it: The plan names permission or speed problems as reasons to revisit the choice.
- Status: The file remains a temporary fallback until the full journeys query is measured.
- Status: The later plan drops the no-access user test and requires disclosure in the README.
- Source file: PLAN-portfolio-complete.md, sections 2, 10 and 12.

## Decision rows

- Date: 2026-12-19.
- Question: Should owners be able to update or delete saved decision rows?
- Options compared: Allow changes to owned rows, or remove update and delete rights.
- Choice: Use append-only rows, without update or delete rights.
- Reason: An owner could change any field on their row, including the owner field.
- What would change it: UNCONFIRMED.
- Source file: skill-lessons.md, Fabric app section, item 3.

## Report scope

- Date: 2026-12-13.
- Question: How many report pages should the project build?
- Options compared: Two pages or four pages.
- Choice: Build two pages, Summary and Growth.
- Reason: The project owner agreed to a smaller report. A further reason is UNCONFIRMED.
- What would change it: UNCONFIRMED.
- Source file: ROADMAP.md, sections 2 and 3.

## Public history

- Date: 2026-12-20.
- Question: How should the project publish a clean history?
- Options compared: A squashed clean branch, rewritten commits, or a new public repository.
- Choice: Use a squashed clean branch for the build repository.
- Reason: The plan calls it the cheapest option and keeps the old history local.
- What would change it: A reader needs the full commit story.
- Source file: PLAN-portfolio-complete.md, sections 2 and 10.
