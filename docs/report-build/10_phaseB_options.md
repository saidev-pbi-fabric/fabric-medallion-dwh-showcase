# Phase B options: how to build the Power BI report with agents (2026-12-11)

Goal: build the 4 report pages from `docs/report-build/contract/report_spec.json` with Codex doing the build, Claude writing the work orders and checking the result. Pick the toolchain on a test of page 1 (easy) and page 4 (drill-through, hardest).

## Facts

| Fact | Source |
|---|---|
| Microsoft `powerbi-report-cli` skill is on. Its tool `powerbi-report-author` 0.1.4 is installed. Modes: planning, design, authoring, management. | [live] `where` and skill file, 2026-12-11 |
| Data Goblin `reports` plugin is off. Its skills (create-pbi-report, pbir-format, pbi-report-design, review-report) are on disk. The marketplace repo licence is GPL-3.0. | [live] settings.json and LICENSE file |
| Those skills tell the agent to use the `pbir` CLI. `pbir` is not installed. | [live] `where pbir` found nothing; skill text |
| `pbir-cli` on PyPI is version 0.9.33, a proprietary binary wheel, "Custom Non-Commercial License": no commercial use, and "paid consulting or development services" count as commercial. No derivative works without consent. | [live] PyPI metadata read 2026-12-11 |
| `pbi-cli` (`pbi.exe`) is installed, with the `power-bi-pages` skill. It was used on earlier builds and kept as a fallback. | [live] `where`; earlier-build survey |
| Our own script `scripts/06_semantic/build_report.py` writes raw PBIR JSON for an older 3-page layout. Not validated. | [live] file header |
| Earlier builds: validate and screenshots missed 3 real defects and a doubled set of 16 visuals. A person found them in Desktop. Plan answer: a duplicate-visual check plus a clean dev-publish screenshot. | [read] earlier-build survey |

## Options

A. **Microsoft skill and `powerbi-report-author`.** Official, installed, validates. Unknown: how well Codex follows it, and what the validator misses.
B. **Data Goblin skills only (GPL), no `pbir` CLI.** The skills hold PBIR format and design rules. Codex writes the files by hand, then `powerbi-report-author validate` checks them. No licence question, nothing to install.
C. **Data Goblin skills plus `pbir` CLI.** Richest tooling. Needs a proprietary binary install and a reading of the non-commercial licence for a portfolio project.
D. **Our own script writes PBIR JSON.** Full control, most work, no skill help.
E. **Simplify: build by hand in Power BI Desktop.** Always possible. Not agent-directed, so it fails the goal of a repeatable agent process.

## Proposed test

- Branches: `try/report-msft` (option A) and `try/report-goblin-skills` (option B). Same spec, same pages (1 and 4), same Codex brief shape, same checks. Option C only if B shows the CLI would clearly add value, and only with Saidev's yes after reading the licence.
- Score on one bar: validator passes, no duplicate visuals, visual types and boxes match the spec (within 8 px), every number matches the model, dev-publish screenshot looks right, fix rounds needed, setup effort, how well Codex follows the skill.
- Nothing from the test branches merges until Phase D writes the process.

## Assumptions that would change the pick

- If `powerbi-report-author` cannot express a spec feature (drill-through page, waterfall, data bars), B and C gain weight.
- If Saidev reads the licence as allowing this personal project, C becomes a fair test.
- If Codex cannot follow either skill without long hand-holding, D or E gain weight.

## Question for review

Is the test fair? What would make A or B win by accident? What is missing from the score bar?

## Review result and changes (Codex design review, 2026-12-11)

Full review: `10_phaseB_options_codex-review.md`. What changed in the test after it:

1. **New option F, the control: Codex edits PBIR directly** from the spec and a known-good starter report, with no authoring skill. It shows whether A or B earns its place. Codex named F the simplest sound option.
2. **Authoring and validation are scored apart.** For each spec feature we record: can the tool author it, and does the validator pass or reject it. A validator that passes a broken drill-through counts as a validator gap, not a win.
3. **Behaviour is tested, not only looked at.** After the dev publish, a Playwright script checks named states against fixed expected values from the spec: drill-through from a chosen customer (target values, retained filters, Back button), waterfall steps, data bars, and one small follow-up change that must not alter anything else.
4. **Fair runs.** Identical clean branches, fresh sessions, same model, same permissions, same brief shape. Claude scores the artifacts without branch labels, and a close result is repeated in reverse order. Time and human help are recorded.
5. **Stricter visual match.** Each required visual is matched by page, type and field bindings. A duplicate that replaced a required visual fails. Clipping and alignment are checked in the rendered page, not by a blanket 8 px rule.
6. **Option C stays out** until we name a gap the `pbir` CLI would close and Saidev has read the wheel's terms for this use.
7. **Cost control.** Page 1 runs on arms A, B and F. Page 4 runs on the two best arms only. That is 5 builds, not 6 or 8.
