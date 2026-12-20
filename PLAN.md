# Project plan: Fabric medallion data warehouse (#dwh-fabric-medallion)

Status: LOCKED 2026-11-30 after the QA session (section 7). Section 7 overrides sections 3 to 5 where they differ.
Personal learning project. No Jira, no employer names in public outputs.

## 1. Goal
Rebuild the Data With Baraa "SQL Data Warehouse" project in Microsoft Fabric, end to end.
Understand every layer well enough to defend each decision in an interview.
Publish the result as proof of work.

## 2. Sources
- Course repo: github.com/DataWithBaraa/sql-data-warehouse-project
  (6 CSV files from CRM and ERP, DDL and load procs for bronze and silver, gold views, quality checks)
- Skills repo: github.com/DataWithBaraa/claude-code-data-engineering-skills
  (data-quality style skills: big-review, contract, data-product, docs, impact, incident, metadata, migration, cost-review)
- Microsoft Fabric skills (sqldw-cli, e2e-medallion-architecture, spark-cli, pipelines)
- Fabric workspace: <WORKSPACE_ID>

## 3. Phases
Phase 1: full load (course scope, translated to Fabric)
- Step 1/8: Setup. Workspace check, one Warehouse, schemas bronze/silver/gold, repo, Notion space.
- Step 2/8: Requirements and architecture. Read the course requirements, draw the architecture.
- Step 3/8: Bronze. Land the 6 CSV files in OneLake, load raw tables (COPY INTO), proc load_bronze.
- Step 4/8: Silver. Cleanse and standardize, proc load_silver, silver quality checks.
- Step 5/8: Gold. Star schema views (dim_customers, dim_products, fact_sales), gold checks.
- Step 6/8: Semantic model and a small report on gold (back in scope, 2026-12-07, see section 7).
- Step 7/8: Orchestration. ONE pipeline: land files > bronze > silver > gold checks > model refresh > pass/fail alert. Schedule it.
- Step 8/8: Tests and evidence. Row counts, check results, run history, screenshots.

Phase 1 close-out (added 2026-12-14, Saidev: "add to the list of phase 1 completions"). Phase 1 is done only when Steps 1 to 8 AND these items are done (C5 to C7 added 2026-12-14, PROPOSED until Saidev confirms the order in docs/phase1-finish-and-showcase-plan.md):
- C1: Spec-driven reference study finished. Article, skill file, guide site and tutorial read (done 2026-12-14). Gap list written against real files (Codex, checked by Claude); four rows still "unclear". Plan: docs/showcase-repos-plan.md.
- C2: Evidence index. One page that links the cold reviews, the lessons log and the proof screenshots, so each claim has a check.
- C3: Showcase repository plan agreed (spec-driven build repo, and the Claude plus Codex repo). Plan: docs/showcase-repos-plan.md.
- C4: DONE 2026-12-14: Phase 2 brief updated with what we adopt from the study (tests from the spec before code, fresh-reviewer test pass, rebuild-from-raw drill).
- C5: Fabric app (old step 6b) on the existing semantic model `sm_dwh_sales`. SDK research first (Microsoft Learn through Codex), then one spec, one build, one fix round. Shows something Power BI cannot.
- C6: Process overview: one Archify diagram of the data flow and the Claude plus Codex working flow, and a page on the spec-driven approach with its honest limits.
- C7: Phase 1 showcase after the above: scrub the workspace id, push scan, GitHub repos (build and process), GitHub Pages site, Notion page, LinkedIn post, short video. Screenshots only.

Phase 2: incremental and complex scenarios
- Adopted from the spec-driven study (2026-12-14, details in docs/showcase-repos-plan.md section 4)
  - Tests from the spec before code: each Phase 2 spec rule becomes a check that returns zero rows when the rule holds, written and reviewed before any load code.
  - Test review pass: a fresh reviewer with no chat history compares spec to tests only, before the code is written.
  - Rebuild-from-raw drill added to the failure drills: drop a layer, rebuild from the landing files, compare counts.
  - Profile every new Phase 2 source before silver work, as in Phase 1 Step 2.
- Lakehouse plus PySpark version, watermark incremental loads, MERGE upserts, SCD type 2 on customers, late data.
- Fabric data agent and a Fabric app on the semantic model (2026-12-07).
- Failure drills: bad dates, duplicate keys, schema change, failed load. You find and fix each one.

Phase 3: showcase
- GitHub repo (core proof), GitHub Pages site, Notion public page, LinkedIn post, short video.

## 4. Way of working
- First-of-kind steps: you click with my guide (Option B). Repeats: I build by API (Option A).
- After each layer: explain, then a quiz (basics first, then scenarios).
- Quiz questions are about Fabric or general data engineering, never about course file names (Saidev, 2026-11-30: "keep the questions specific to fabric or in general generic not related to actual course").
- Markdown in the repo is the source. Notion gets a short page per step.
- Each step ends with a commit and one evidence item.

## 5. Fabric design (draft)
- One Fabric Warehouse, three schemas. T-SQL, as in the course.
- Fabric differences to learn: no BULK INSERT from local disk (use COPY INTO from OneLake), no IDENTITY in older guidance (check live), Direct Lake semantic model.

## 6. Showcase design (draft)
- Repo first. Then a one-page GitHub Pages site with a clear flow and light animation.
- Claude artifacts: use them to draft the explainer pages and the quiz, then copy the final HTML to GitHub Pages.

## 7. Open questions (QA session)
See chat. Answers get written here, with date.

- Q1 (2026-11-30, Saidev): "Tables for gold, drop the semantic model." Step 6/8 is removed. The pipeline ends at gold checks plus a pass/fail alert. Gold is physical tables built from silver, not views.
- Git (2026-11-30, Saidev): no Fabric Git integration. Export item definitions to the repo by script. Branching: main (protected), dev, feature/<step>, PRs with template and Codex review. Evaluation design still under discussion.
- Q2 (2026-11-30): "Option 2, pipeline copy." A pipeline Copy activity gets the 6 CSVs from the course GitHub repo URL.
- Q3 (2026-11-30): "Option 2, landing zone first." Raw files land in a Lakehouse at Files/landing/<source>/<date>/, then COPY INTO loads bronze.
- Q4 (2026-11-30): "Option 3, two levels." Critical checks (duplicate keys, null keys, orphan facts) block the pipeline and the merge. Warning checks (ranges, row-count drift, formats) only log. All results go to audit.dq_results.
- Diagrams (2026-11-30, Saidev): "Use Excalidraw for this." Not Mermaid ("not aesthetic or looks for presentation"). Excalidraw files and SVG/PNG exports live in docs/diagrams/.
- Local work (2026-11-30, Saidev): everything local stays in this repo folder. Raw CSVs in data/raw/ (git-ignored).
- Q5 (2026-11-30): "Option 1, one workspace." Saidev already does dev/QA/prod deployment pipelines in daily work, so promotion is out of scope.

- Diagrams (2026-12-02, Saidev: "Yes, Archify"): Archify replaces Excalidraw after a side-by-side test of the architecture diagram. The Excalidraw file and its script stay in the repo as a backup only.
- Q6 (2026-12-02, Saidev: "yes, agree"): stopping checks run on silver and gold only; bronze checks only log warnings. Order: copy > bronze > bronze checks (log only) > silver > silver checks > gold > gold checks > alert. Task-level plan: docs/execution-plan.md.
- Work orders (2026-12-06, Saidev: "Do you approve the work-order method and the config-table design for Step 3? Yes"): before each step Claude writes a one-page work order in docs/work-orders/ (what Codex builds, what Claude checks, what Saidev clicks). Saidev approves it first. Codex does the volume work; Claude orchestrates, checks live Fabric and reviews. First one: wo-00 (Codex status row colours, built and reviewed 2026-12-06).
- Metadata-driven load (2026-12-06, same answer "Yes"): Phase 1 adds a config table that lists each source file or table, and one loop that copies each row. The load stays a full load (the course reloads everything; incremental, watermark and upsert stay Phase 2). Pattern learned from reading a working pipeline definition read-only: config table > loop > switch full or incremental > update config row > data checks > alert. Notes in the repo use generic names only (no employer names).
- Semantic layer (2026-12-07, Saidev: "Yes, option B"): this replaces the "drop the semantic model" part of Q1. Gold stays physical tables. Phase 1 adds back Step 6/8: one small semantic model on gold plus one Power BI report, so Phase 1 shows the full chain from source to user. Phase 2 adds a Fabric data agent and a Fabric app on top of the semantic model, built on Lakehouse gold. Rejected: A (stop at gold, no end-to-end demo) and C (all four in Phase 1, too much scope). Process per script, same as silver: Claude writes a design sheet (what, why, structure), Saidev and Claude discuss it one item per turn, then Codex builds after his yes.
- Bronze load method (2026-12-06, Saidev: "Lets do option B for this version and for phase 2 lets do the no code route"): Phase 1 loads bronze with a stored procedure (bronze.load_bronze, COPY INTO from the Lakehouse, one log row per file). Phase 2 revisits the no-code route: a pipeline Copy activity from the Lakehouse into the Warehouse table. Reason for B now: truncate and load roll back together, logging stays in SQL, closest to the course.
- Showcase repos and spec-driven study (2026-12-14, Saidev: "Next steps makes all the sense" and "Yes makes sense can we document this"): one new spec-driven repo with Phase 1 as version 1 and Phase 2 as version 2, plus the separate Claude and Codex repo. Four close-out items (C1 to C4) now gate "Phase 1 done". Detail: docs/showcase-repos-plan.md. Rejected: two repos, one per phase. REVISED 2026-12-14 (Saidev): the split is by purpose. Repo A is the build (pipeline, model, report, Fabric app on the existing semantic model, tests, proof). Repo B is the process (Claude plus Codex, spec-driven work, testing, evaluation, quality rules). A Phase 1 showcase now happens after Phase 1, with the Fabric app inside Phase 1. Plan: docs/phase1-finish-and-showcase-plan.md.

Locked item list: landing Lakehouse, one Warehouse (schemas bronze, silver, gold, audit), one pipeline (copy > bronze > bronze checks > silver > silver checks > gold > gold checks > alert; order per Q6).
