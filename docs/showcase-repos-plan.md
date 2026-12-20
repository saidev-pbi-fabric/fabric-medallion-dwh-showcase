# Showcase repositories and the spec-driven study

Date: 2026-12-14. Status: plan, agreed in chat, nothing built yet.
Rule: generic names only. No employer names, no workspace IDs, no secrets.

## 1. Why this file exists

Saidev read an article on spec-driven data engineering and saw that our Phase 1 work already follows much of it.
He wants two public repositories that show how we work, and a Phase 2 version that improves on Phase 1.
Source of truth for decisions: PLAN.md section 7. This file holds the detail.

## 2. What the author proposes [read 2026-12-14]

Sources read in full: the article (13 Dec 2026) and the SKILL.md file of the author's repository.
Guide site and tutorial: read 2026-12-14 by a Claude web-fetch helper, because Codex had no network access. Both pages loaded.

Tutorial additions beyond the article and skill file [Source: tutorial]:
- Seven steps: spec, separate raw ingestion, business-rule tests before SQL, SQL tested on a local engine, Parquet layout check, DAX measure tests run locally, deploy with refresh gated on passing tests.
- Step 3 uses a fresh agent to try to break the tests ("show how buggy SQL could pass all tests"). The main author still writes the tests. So this is adversarial review, not separate authorship.
- Order in the tutorial is spec, ingestion code, tests, SQL. Ingestion is coded before any test. Only the transformation step is test-first.
- Not covered on either page: data profiling, idempotency, a replay procedure, numeric cost limits.

- Scope: the transformation layer only (raw files in OneLake to tested star-schema tables). Ingestion and the semantic model stay human-owned.
- Order: spec first, tests second, code third. The spec has a human gate: the agent never invents business rules, grain or production IDs.
- A human owns the spec and tests. AI writes the code. A fresh chat challenges the tests against the spec. The chat that wrote the code never approves its own tests.
- Tests: each spec rule becomes a custom check that returns zero rows when the rule holds. Basic checks (unique, not null) miss meaning errors.
- Raw files stay untouched. Recovery means rebuilding from raw, never patching production by hand.
- Incremental loads use a watermark table and date bounds so large facts are not fully scanned.
- Stated limits: tests only check what you thought to ask. Batch BI work only. Weak spots in some Fabric tools, each with a workaround.

Not adopted: dbt, DuckDB, Iceberg, Polars, LakeSail. Fabric-native tools meet our needs (design gate: remove or simplify first).

## 3. What we already do (Phase 1)

| Idea | Our evidence |
| --- | --- |
| Spec and locked decisions | `PLAN.md` section 7 records dated decisions; `docs/gold/gold_design.md` contains the gold design. |
| Raw landing, then layers | `docs/execution-plan.md` describes landing and the layers; `sql/03_bronze/04_load_bronze.sql` loads bronze. |
| Quality checks per layer | `sql/03_bronze/05_check_bronze.sql`, `sql/04_silver/03_check_silver.sql` and `sql/05_gold/03_check_gold.sql`; policy in `PLAN.md` section 7. |
| Fresh reviewer | `docs/work-orders/wo-08-plan-cold-review-1.md`, `docs/work-orders/wo-08-plan-cold-review-2.md` and `docs/work-orders/wo-08-plan-cold-review-3.md` review the Step 8 plan. |
| Human approval gates | `PLAN.md` section 7 records the work-order approval policy; `docs/work-orders/wo-05-gold-sql-brief.md` records gold decisions. |
| Recorded stumbles | `docs/skill-lessons.md` and `docs/report-build/lessons/LESSONS.md`. |

## 4. Gap assessment (C1)

| Practice | Status | Evidence and next step |
| --- | --- | --- |
| Write tests from the spec before code | confirmed gap | `docs/work-orders/wo-03-silver-sql-brief.md` and `docs/work-orders/wo-05-gold-sql-brief.md` request load and check scripts in the same build. Git history (checked 2026-12-14): the silver first draft (commit b9e40b5) and the gold commit (0d353e5) each hold the load and check scripts together, so checks were written beside the code, not before it. Phase 2 requires tests from the spec before implementation. |
| Fresh reviewer compares spec to tests separately | unclear | `docs/work-orders/wo-08-plan-cold-review-3.md` reviews a test plan, while `docs/work-orders/wo-05-gold-sql-brief.md` calls for a build acceptance review. Neither establishes a separate test-only review across Phase 1. Add one to the Phase 2 proposal. |
| Rebuild from raw drill | unclear | `docs/proofs/gold-failure-drill/README.md` covers rollback of a copied gold load, and `docs/step8_plan.md` proposes a bad-input recovery. Neither demonstrates a full rebuild from raw. Consider an isolated Phase 2 drill. |
| Profiling as its own step | already covered | `docs/execution-plan.md` Step 2 records profiling; `scripts/01_profile_sources_readonly.py` and `docs/profile/profile_facts.json` provide the script and output. Repeat for new Phase 2 sources. The author has no profiling step, so here we are ahead. |
| Numeric cost guardrails | unclear | `docs/step8_plan.md` says cost is unknown without a recorded source. Neither we nor the author's article, skill file, guide site or tutorial set a numeric budget. Decide whether to set one after measuring the workload. |

Course limits: `docs/work-orders/wo-05-gold-sql-brief.md` records that the course uses views and reload-dependent surrogate keys. This project uses physical gold tables; stable keys remain a Phase 2 design choice. `docs/step8_plan.md` notes that demo data cannot establish production scale or availability.

## 5. Showcase repositories (decision: one new repo, two versions)

Compared:
1. One repo, Phase 1 as version 1, Phase 2 as version 2 (tags). Chosen: one story, one place.
2. Two repos, one per phase. Rejected: splits the story and doubles the upkeep.
Assumption that would change the pick: if Phase 2 must stand alone for a different audience.

Update 2026-12-14 (Saidev's view, after Step 8 planning): the split is by purpose, not by method.
Repo A (the build): the pipeline, model, report, Fabric app (built on the existing semantic model), tests and proof screenshots. Phase 1 is version 1, Phase 2 is version 2.
Repo B (the process): how Claude and Codex worked together, how we did spec-driven work, testing and evaluation, the cold reviews, the gap list above, the lessons log and the rules that keep quality up. The spec-driven story lives here, not in Repo A.
Earlier wording (superseded): Repo A was "spec-driven Fabric build" and Repo B was "how Claude and Codex drove the work". Revised order and Phase 1 launch: `docs/phase1-finish-and-showcase-plan.md`.
Showcase rule (CLAUDE.md): screenshots only, never the real workspace.

## 6. What is distinctive (inferred, no market survey)

1. Cold reviews on every step. Goes in Repo A.
2. Lessons log plus checks that run on a schedule. Goes in Repo B.
3. Saved proof for every claim, next to a short note. Goes in Repo A.

## 7. Next steps

1. Guide site and tutorial read (done 2026-12-14).
2. Resolve the four unclear gap rows by checking the order in which the Phase 1 checks were written (C1, needs a look at git history).
3. Build the evidence index (C2).
4. Create Repo A after Saidev says yes (C3). Update the Phase 2 brief (C4).
