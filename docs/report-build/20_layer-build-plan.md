# Page 1 layer build plan (2026-12-12)

Goal: build the Summary page in Power BI so it matches the HTML mock-up, one layer at a time, with no clicks in Power BI Desktop. Every layer proves that it followed the skills.

## Decisions (Saidev, 2026-12-12)

- Build with the Microsoft skill (`powerbi-report-cli`) and its `powerbi-report-author` tool. Use the Data Goblin guides (`pbi-report-design`, `modifying-theme-json`) for design rules.
- The PBIR CLI is out of scope for now, to save tokens.
- Build one visual of a kind at a time: place it, fix it, lock it. Do one KPI card end to end, then copy it to the other three.
- No last-30-days research for now.

## Three builds (Saidev, 2026-12-12, replaces the 7 layers below)

The 7 layers below were too slow and used too many tokens. Page 1 now takes 3 builds. Each build has one record, one brief, one pipeline run, one side-by-side picture, one list of gaps and one fix round. The layer check and the 2-round stop rule stay.

1. Build 1: the divider fix from layer 1b, the three navigation buttons, the Year and Country filters, and one KPI card (Sales) as the pattern.
2. Build 2: the other three KPI cards copied from the pattern, and the three charts (sales by month and year, orders by year and basket type, what changed).
3. Build 3: tooltips, cross-filtering between visuals, and the last polish from the full-page side-by-side.

Unattended run rules (Saidev, 2026-12-12: "if I do not respond, finish build 1, 2 and 3"):
- Run all three builds in order through `scripts/06_report/17_run_layer_pipeline_WRITE.py`. Commit each finished build on the working branch. Never push.
- Stop and wait for Saidev on any `STOP`, any scope change, any delete, or when the Claude 5-hour limit passes 80%.
- Write a short report after each build to `docs/proofs/layers/<build>/PIPELINE.md` with time and tokens. Saidev gives the final yes or no.

## Layers (old plan, kept for reference)

1. Page frame: canvas size, background, theme file from the mock-up colours, title.
2. Page navigation.
3. Filters (slicers).
4. One KPI card, end to end: number, change against the earlier year, trend line, colours, tooltip.
5. The other three KPI cards, copied from layer 4.
6. One visual of each remaining kind (chart, matrix), one layer each, then their copies.
7. Interactions: cross-filtering between visuals and the tooltips on every visual.

Before layer 1, commit the starting report folder. The check needs the report to be in git before the first layer record.

## Loop for each layer

1. Before the build: write the layer record (below) with the allowed files, the rules quoted from both skills, and the lookup commands. Commit the record alone. That commit is the base for the check.
2. Build: Codex (Terra) writes the files. It runs the recorded `powerbi-report-author` lookups (catalog, formatting, expr, theme) and saves each output.
3. Validate with `powerbi-report-author validate`, then save the file hashes in the record.
4. Run the process check: `python scripts/06_report/14_check_layer_readonly.py <record>`.
5. Publish, take a screenshot in Edge at 1366 px, and compare it with the same area of the HTML: size, position, numbers, colours, tooltip.
6. Codex reviews read-only and returns pass or fail for each quoted rule.
7. If all checks pass, commit the layer. It stays locked. Later layers do not change its files.

## Who checks what (Saidev, 2026-12-12)

The builder never judges its own work. The rendered page in the dev workspace is the main test.

1. Codex builds the layer. It is the builder only.
2. Scripts run the file checks: the validator and the layer check. These are fixed rules, not an agent's opinion.
3. A script publishes the layer to dev. Edge takes a screenshot of the report canvas. The script fails if the report did not load or shows an error box.
4. A script reads the values shown on the page and compares them with the expected numbers (layers with data only).
5. Claude, not the builder, puts the report canvas next to the same HTML area and scores size, position, colour and text.
6. Saidev gives the final yes or no on one side-by-side picture.

## What counts as done

- The process check prints `LAYER <name>: PASS`.
- The screenshot matches the HTML for size, numbers, colours and tooltip.
- The Codex review passes every quoted rule.

## Style fixes and scope changes (Saidev, 2026-12-12)

A style fix makes a layer match the HTML more closely without changing what the page shows: size, position, colour, font, spacing. A style fix can run without asking. A scope change alters what the page shows or does: a new or removed visual, a different field or measure, a different filter or interaction. A scope change needs Saidev's yes before the build.

## Stop rule

If a layer still fails after 2 fix rounds, the check prints `STOP`. We then review the process together before the next layer. Possible changes are a different skill, a template visual, or one manual reference build. Saidev decides.

## Process review point

After layer 5 (all four cards), compare the time and tokens spent with the Phase B build. If the layered build is not faster to a finished visual, review the process before layer 6.

## Layer record format

One JSON file per layer in `docs/report-build/layers/`. Lookup outputs go in a folder of the same name.

```json
{
  "layer": "04_card-sales",
  "report_dir": "../../../fabric/rpt_dwh_sales.Report",
  "allowed_paths": ["definition/pages/summary/visuals/p1-sales-card/*"],
  "fix_rounds": 0,
  "rules": [
    {"visual": "summary/p1-sales-card", "source": "msft", "file": "references/authoring/card.md", "quote": "<exact text from the file>"},
    {"visual": "summary/p1-sales-card", "source": "goblin", "file": "pbi-report-design/references/cards-and-kpis.md", "quote": "<exact text from the file>"}
  ],
  "lookups": [
    {"visual": "summary/p1-sales-card", "command": "powerbi-report-author formatting ...", "out": "04_card-sales/formatting-card.json"}
  ],
  "validation": {"file_hashes": {"definition/pages/summary/visuals/p1-sales-card/visual.json": "<sha256>"}}
}
```

The `msft` path is relative to the Microsoft skill folder. The `goblin` path is relative to the Data Goblin skills folder. Rules from the `pbir-cli` folder do not count.

## What the process check covers

- 0. Plan first: the record was committed alone before the build. Its allowed files, rules and lookup commands did not change after that.
- A. Scope: only the allowed files changed.
- B. Rules: each changed visual cites a Microsoft rule and a Data Goblin rule. Each quote is found in its file with the same words and case. Only line breaks and extra spaces are ignored.
- C. Lookups: each changed visual has a saved tool lookup. The check runs the lookup again, and the result must match the saved output.
- D. Validator: the check runs the validator again. It finds no error in a changed file.
- E. No edit after validation: each file still matches its saved hash. A deleted file needs the value "deleted".

The builder writes the record. Check 0 and the new runs in C and D catch most shortcuts. The check cannot prove that a rule was applied well. The screenshot comparison and the Codex review cover that.

Tests: `python scripts/06_report/15_test_check_layer_readonly.py` runs 7 cases with known answers. 7 of 7 passed on 2026-12-12.

## Known risk for layer 4

The Microsoft validator reports the card trend line as an error today ("Unknown role TrendVisualCategory" on the Phase B cards). In layer 4, either the build finds a form that the validator accepts, or we record the validator gap and Saidev decides.
