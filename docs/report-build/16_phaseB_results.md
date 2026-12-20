# Phase B results (2026-12-11)

Question: which toolchain builds the Power BI report best, and what does it cost?

## What we tested

Page 1 (easy) on three arms, same spec, same brief, same checks. Page 4 (hardest) on the winner only.

- Arm A: Microsoft `powerbi-report-cli` skill and the `powerbi-report-author` tool.
- Arm C: Data Goblin skills and the `pbir` CLI (installed 2026-12-11 with pipx, licence read, personal learning use).
- Arm F: no skill, no tool, only file edits. Baseline. Dropped after round 1 and 2 (Saidev, 2026-12-11).

## Page 1 scores after round 2

| Check | Arm A | Arm C |
|---|---|---|
| Visuals match the spec (10 of 10, boxes within 8 px) | Yes | Yes (navigator is a group) |
| Numbers on the published report, default and Australia states | 5 of 5 both | Text found 5 of 5, but the cards show no visible main number |
| Microsoft validator | 18 errors (design rules) | 13 errors |
| Data Goblin `pbir` validator | Passed | Passed |
| Look in Edge at 1366 px | Best of the two. Delta labels show "--", matrix Total column clipped | Cards hide their main number, matrix clipped |

Round 1 for arm F matched C: compact numbers ("16M") and empty navigator buttons.

## Page 4 on arm A's method, model GPT-6.1 Terra

Published as `zz_test_A_p4`. Customer AW00012132 shows France, 5 orders, sales 13,294, first order 2011-01-30, last order 2013-10-17, and the five order rows match the model. Back button present. Subtitle clipped. Drill-through from a source page is untested because page 3 is not built.

## Findings

1. The Microsoft tool only looks up, formats and validates. Codex still writes the files, so arm A's edge comes from the skill rules.
2. The two validators disagree. The Microsoft one is stricter on design rules. Neither checks what the page looks like. Only a rendered check does.
3. The scorer found text that was in the page but not visible. A visible-value check is needed.
4. Terra built page 4 as well as Sol built page 1, at about half the price per token.
5. Reviews on Terra found 3 of the 4 problems that Sol found. Luna found none of them and added a false alarm.

## Decisions (Saidev, 2026-12-11)

- Drop arm F. Page 4 on one arm only.
- Codex default model is now GPT-6.1 Terra.
- Test reports stay in the dev workspace until Saidev says to delete them.

## Open

- Pick the winner. Recommendation: arm A.
- Fix pass for the visual gaps, one round, on Terra.
- Pages 2 and 3.
- Process document and constraints file (Phase D).
