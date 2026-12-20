# Report build flow: steps, tools and what "done" means

Written 2026-12-13 for the 2-page report (Summary, Growth). One flow, no extra loops. Each step names the tool or skill, the goal that must be true before we say done, and the loop limit.
Claude conducts. Codex builds. Saidev decides what the report shows and says yes at each gate.

## Step 1: HTML v2 (the blueprint) [in progress]

- Jobs, small and in order: A pages and sparklines, B contract check with tests and export, C stress view, behaviour file, expected values, version pin.
- Tools: Codex (`gpt-6.1-terra`) builds. Claude takes the screenshots, because the Codex sandbox cannot start Edge. Rules for visuals: the Tabular Editor blog notes in `~/.claude/references/pbi-visual-sources.md` and the Data Goblin guide `pbi-report-design` (read by file path, the plugin stays off).
- Goal (done means all true): the contract check and its tests print PASS (quote the lines); every number equals `live_values.json` or a fetched query file; an independent read-only Codex review gives a verdict per criterion of brief 35 and Claude has read it; Saidev looks at both pages in Edge and says yes; design v2 is logged in the decisions log.
- Loop limit: one fix round after the review. A second round only for items that miss the written goal.

## Step 2: Semantic model changes

- What: the measures the design needs (Buyers YoY %, Sales per Order YoY %, a live subtitle text per page, Sales change, Top country share of growth, Top category share of growth, Products that declined, Product sales change). Saidev says yes to each one first.
- Tools: skill `powerbi-authoring:semantic-model-authoring` for DAX and TMDL rules, the model files in `fabric/sm_dwh_sales.SemanticModel`, the same deploy path used for earlier measures. The hosted modeling server returns 403 here, so do not rely on it.
- Goal: each new measure, run as a live DAX query, returns the value in `expected_values.json`; the model refreshes with no errors; the change is committed.
- Loop limit: one pass. A wrong value is a bug to fix, not a new design round.

## Step 3: Power BI page 1, then page 2

- Tools: Codex builds from `report_spec_v2.json` and the H4 theme made by `24_tokens_to_theme_WRITE.py`. Skills it follows: Microsoft `powerbi-authoring:powerbi-report-cli` (design and author) and the Data Goblin guides `pbi-report-design` and `modifying-theme-json`. Run through `scripts/06_report/17_run_layer_pipeline_WRITE.py` (build, file checks, publish, screenshot). Layer check `14_check_layer_readonly.py`.
- Claude reads ONE screenshot per build and compares it with the HTML picture.
- Goal: boxes within 4 px of the spec; numbers equal `expected_values.json`; colours come from the theme tokens; the layer check passes; Saidev says yes.
- Loop limit: one build, one fix round, accept about 80 percent. Stop after 2 failed fix rounds and review the process (review goal rule).

## Step 4: Wrap up the report (stage 1)

- Lessons: every stumble goes into `docs/report-build/lessons/LESSONS.md` the same turn.
- Notion Step 6 page: fetch first, small replacements, no employer names, no secrets.
- Move the report scripts and docs onto `feature/06-semantic`, open the pull request into dev.
- The `zz_test` reports are deleted only when Saidev says so.

## Step 5: Fabric app (stage 2, later)

After stage 1 is published. First look up the SDK, then write 3 lines on what the app is for. No HTML mock-up first (see ROADMAP section 4).

## What is NOT in this flow

The new design-review skill, the GitHub Pages site, the second repo and the full blog scan. They wait until stage 1 ships.
