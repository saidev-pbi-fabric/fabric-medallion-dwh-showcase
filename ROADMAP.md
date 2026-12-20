# Roadmap: every pending step in order

Version 2, 2026-12-13. This replaces the first version after Saidev's change of plan.
Owner: Saidev decides, Claude conducts, Codex builds.
State lives in `resume-cards/dwh-fabric-medallion.md`. This file holds the order. Change both in the same turn.

Tags: AGREED = Saidev said it (his words, dated). PROPOSED = Claude's suggestion, Saidev has not agreed. DONE, PARTLY, OPEN, PARKED are statuses.

What changed from version 1 (so you can find the new parts):
- NEW: section 1 (goal and positioning), section 4 (Fabric app), section 5 (showcase), section 6 (GitHub Pages comparison), section 7 (open decisions), section 10 (checks before launch).
- CHANGED: section 2 (steps 6 to 8, was section A), section 3 (report plan, was section B, now 2 pages).
- MOVED: parked work and housekeeping, now sections 8 and 9.

## 1. The goal (why this project exists)

AGREED (Saidev, 2026-12-13): show one complete, working, end to end Fabric build, made with Claude Code and Codex, with guardrails, evals and checks. The proof must stand out from copied course projects. The positioning is a full end to end Fabric data and BI engineer. It is not "a BI person who also does some data engineering".

What a reader must see in a few seconds:
1. Source to user, all in Fabric: files, bronze, silver, gold, Data Factory pipeline, semantic model, Power BI report, and later a Fabric app.
2. It runs: pipeline run history, check results, a working report.
3. It was built with AI under control: the process, the guardrails, the evals, the checks and the cost per build.
4. It is not a copy: our own design decisions, our own tests and a lessons log.

## 2. Build steps (course steps 6 to 8, changed)

Steps 1 to 5 (setup, requirements, bronze, silver, gold): DONE.

| Step | What | Status |
|---|---|---|
| 6/8 | Semantic model and a small Power BI report on gold. Report size AGREED: 2 pages, not 4 (Saidev, 2026-12-13: "if it is 2, it is amazing"). Fabric app comes later as an update, see step 6b | DONE except the pull request into dev (2026-12-13): both pages built, published as Sales Review, validated against SQL, notes written |
| 6b/8 | Fabric app on the semantic model, shipped as a labelled update after the report | OPEN. PROPOSED |
| 7/8 | Orchestration: one Data Factory pipeline, files to bronze to silver to gold checks to model refresh to pass or fail alert, with a schedule | OPEN |
| 8/8 | Tests and evidence: row counts, check results, run history, screenshots, the evals and guardrails write-up | OPEN |

REVISED 2026-12-14 (Saidev): the Fabric app is now INSIDE Phase 1, built on the existing semantic model `sm_dwh_sales`, before the Phase 1 showcase. Rule: one written spec, one build, one fix round. The two-stage idea (app as "v1.1") is now only the fallback if the SDK blocks us. Order and detail: `docs/phase1-finish-and-showcase-plan.md`.
Earlier proposal (superseded): ship in two stages. Stage 1 = pipeline + model + report, published and posted. Stage 2 = the Fabric app as "v1.1".

## 3. Step 6 report finish plan (2 pages)

0. The flow, tools and "done" goals for each step are in `docs/report-build/36_report_build_flow.md`.
1. Choose the 2 pages (DONE 2026-12-13: Summary and Growth). PROPOSED: page 1 Summary (already built) and one page that adds the most new insight. The other two pages in the old spec are dropped, not built.
2. HTML design v2 for the 2 pages only. AGREED (Saidev, 2026-12-13): HTML for 2 pages with the refinements, then copy to Power BI.
   - Brief: `docs/report-build/33_html_v2_brief.md`. It was written for 4 pages and needs a cut to 2 pages and a lighter list of deliverables. PROPOSED: keep tokens, one contract check, stress page, screenshots, handoff. Move the portable standard files to the playbook repo (section 5).
   - Codex ran once on 2026-12-12 and stopped with only the tokens file, the theme file and a test (uncommitted, unreviewed).
3. Run the contract check and its tests, quote the PASS lines.
4. Independent read-only review, with the brief as acceptance criteria.
5. Saidev opens the pages in Edge at 100%, says yes or changes them. Log "design v2" in `docs/report-build/28_decisions_log.md`.
6. Add the 2 YoY measures only if v2 uses them (needs Saidev's yes).
7. Build page 2 in Power BI. One build, one screenshot, one fix round (see open decision D1). Page 1 only where v2 differs a lot.
8. Notion Step 6 page (fetch first, small replacements, no employer names).
9. Move the report scripts and docs onto `feature/06-semantic` and open the pull request into dev.

## 4. Fabric app (step 6b)

Open facts: I do not know the SDK Saidev called "Rayfin". I have not checked it. A lookup comes before any plan (see D3).

When to design it: LATER, after stage 1 is published. Why: (1) the app reads the same model, so nothing new needs designing until the SDK is known; (2) the SDK is unchecked, so a mock-up now may not match what it can build; (3) it saves tokens while the report is unfinished. What we do now: write 3 lines on what the app is for, nothing more.

PROPOSED approach:
- Do not build an HTML mock-up first. The app reads the same semantic model, so the model is the reference. A short written screen list is enough.
- Do not repeat the report. The app should show something the report cannot, in a small way. Write-back is out of scope (AGREED: "just feature fitting").
- The story is end to end with AI, not app features.

## 5. Showcase and positioning

Where it lives (PROPOSED, see section 6 for the comparison):
- Repo 1: this project repo (code, SQL, pipeline, model, proofs). Core evidence.
- Repo 2: an AI-assisted build playbook (how Claude Code and Codex work together on a $20 plan each, guardrails, evals, checks, cost per build, lessons log). The local playbook folder is the start of it. Not pushed yet.
- A GitHub Pages site that reads like a personal site and links both repos. One page per idea: the pipeline, the report, the process, the numbers.
- LinkedIn posts: stage 1 and stage 2, each linking to the site.

Push scope (Saidev, 2026-12-12): only process, skeleton and reusable instructions. Never client data, client reports or screenshots of client reports. Nothing is pushed yet.

## 6. GitHub Pages: is it the right choice?

Answer (checked from knowledge, not from a live lookup, so verify limits before launch): yes, it can look polished.
- It hosts static pages for free from a repo. Claude Code and Codex can write the pages, so there is no extra tool to learn.
- The URL is `<account>.github.io/<repo>`. A custom domain is possible later and costs only the domain.
- It supports full custom HTML, CSS and JavaScript, so any design is possible, including our Cohere light theme.

Options compared (design gate):
| Option | Cost | Effort | Fit |
|---|---|---|---|
| A. GitHub Pages | free | lowest, same repo | PROPOSED pick |
| B. Netlify, Vercel or Cloudflare Pages | free tier | one more account | only if Pages limits hurt |
| C. Notion public page | free | low, but little control over design | keep as the short summary only |
| D. Remove the site, README only | free | lowest | too weak for the standing out goal |

What would change the pick: a need for a form, login or server code (then B), or a wish for a clean domain (then add a custom domain to A).

## 7. Open decisions (max 3)

- D1: One fix round and 80% accepted (lean plan, 2026-12-12) against the review goal (stop after 2 failed rounds, match size, numbers, colours). The Codex review of this file found the clash. PROPOSED: one fix round, a second only for items that miss the review goal's list.
- D2: Which 2 pages.
- D3: Look up the app SDK, then choose the app scope.

## 8. Phase 2 and parked work

- Phase 2: Lakehouse and PySpark, watermark loads, MERGE, SCD type 2, late data, failure drills, bronze no-code route, data agent.
- PARKED: report scan for recipes, more recipes, B-lite deferred pieces (doctor and new-engagement scripts, adapter split, skill).

## 9. Housekeeping

- 71 local commits on `try/report-base` are not pushed. PROPOSED: a backup push after a scan for client data, with Saidev's yes.
- `CLAUDE.md` working change holds a wrong rule. Do not commit it as written.
- Weekly checks report shows FAIL TRENDS=4. Read it and propose a fix.
- Delete the `zz_test` reports only when Saidev says so.
- `scratch/` is not git-ignored.

## 10. Checks before launch (do not skip)

Claude runs each check with a live lookup and quotes the result. Saidev gets the list when the site is about to go live.
- GitHub Pages limits: site size, monthly traffic, repo visibility rules for a free account, and whether a private repo can publish a site. Source: GitHub Docs, looked up live.
- URL form and custom domain steps. Source: GitHub Docs.
- The Fabric app SDK Saidev called "Rayfin": what it is, what it needs, its limits and cost. Source: Microsoft Learn through Codex.
- Push scan: no client data, no client report, no employer name, no secrets in anything that goes to GitHub.
- Employment agreement check, before the first public push (Saidev's own action).
- Every link and every command on the site tested with Saidev's rights, not mine.
- Humanizer run on the site text, and the site opened in Edge at 1366 px wide with no sideways scroll.

## 11. Parked ideas (captured 2026-12-13)

- Skill `powerbi-design-review` (Saidev pasted a full prompt on 2026-12-13): a read-only, evidence-based design review skill with 5 categories (visual selection, layout, colour and accessibility, storytelling, navigation), severity levels, and three stages (before build, during, before deploy). Sources named in the prompt: From Data to Viz, ColorBrewer, Dashboard Design Patterns, Storytelling with Data, Dataviz Inspiration. STATUS: PARKED. Reason: it overlaps with the Data Goblin skills `review-report` and `pbi-report-design`, which are on disk, and with our cold-review step. WHEN: after stage 1 (report published). THEN: first try the Data Goblin skills plus the Tabular Editor blog rules, and build a thin skill only for the gap that remains. The full prompt text is in `docs/report-build/reference/parked_skill_powerbi-design-review.md`.
- Power BI skill pack plan (Saidev, 2026-12-15, ACTIVE, replaces the PARKED status above; stage 1 is published). Order:
  0. DONE 2026-12-15: blog index of 165 posts and 44 tags (`~/.claude/references/te-blog-index.md`), refreshed weekly by the Monday checks ("start when available" turned on).
  1. Gap read: Data Goblin `review-report` and `pbi-report-design` against the design-review prompt. Read only.
  2. Blog rules: read the Data Visualization, Dashboard Design and Power BI Report posts (approximately 29 tag hits) and write short rules.
  3. Template library (Saidev yes 2026-12-15): copy https://github.com/data-goblin/powerbi-macguyver-toolbox locally (bar charts, KPI cards, line charts) and list each template with what it is for, so builds copy proven visual files and do not guess.
  4. Build the thin `powerbi-design-review` skill from the parked prompt, gaps only.
  5. Test it on the Sales Review report.
  6. Router skill: one starting point that lists every Power BI skill and when to use it.
  Models (Saidev yes 2026-12-15, "Yes, use them"): Codex GPT-6 Luna reads blog posts and lists templates; GPT-6.1 Terra takes screenshots and visual checks; GPT-6.2 Sol builds skills. Codex CLI updated to 0.177.4 and kept current weekly.
  Done criteria (Saidev yes 2026-12-15, option B, global): every planned task (3 or more steps, or over 1 hour) in every project gets a "Done when" line per step; a check refuses a plan without them; each step writes its own goal file; the Codex review grades that step's goal file, not a stale project goal; after the plan is locked Claude runs the steps and stops only on an unfixable failure or an agreed decision point. Build this first, before step 1.
  Template flow (Saidev yes 2026-12-15): copy the repo; convert the 57 templates from the 2023 single-file report.json layout to PBIR (one file per visual); list each with name, use and picture (94 PNGs in repo); at design time show matching templates as pictures in an HTML page for Saidev to pick; at build time Codex copies the picked visual file and changes only the fields. Done when: all 57 converted and open without errors, each has a picture and a use line, one test visual copied into a test report.
  LOCKED 2026-12-15: see `docs/report-build/PLAN-LOCK-skill-pack.md` (steps 0 to 6 with Done when lines). Template package PARKED until after them: `docs/report-build/reference/parked_template_package.md` (license is non-commercial, read 2026-12-15).
  Next report round (Saidev 2026-12-15, "save it before I forget"): SVG visuals made by DAX measures inside tables and matrices (sparklines, bars, bullets per row), source https://dataaxe.substack.com/p/creating-dynamic-svg-visuals-in-power . Sales Review uses none today (grep of model and report: 0 SVG measures); its card trends are area charts. Kurt's toolbox also has SVG measure templates (kpi-cards/all-svg-measures-templates.te3daxs, parked package).
  Open fix: Sales Review > Summary, the 4 small area-chart trends beside the KPI cards (Sales, Orders, Buyers, Sales per Order) show blank in the published report [live 2026-12-15 screenshot]. Cause not found yet: see `docs/report-build/reference/sparklines_blank_investigation.md`.
  PARKED (Saidev yes 2026-12-15, "Yes, park it"): the read-only comparison of the published Sales Review against the local files, to find why the 4 Summary trends look blank. Runs FIRST in the next report round, before any fix (steps: download the published definition with script 46 and diff it, screenshot in a large window and in the editor, compare with Build 5 proof pictures). No report change until then.
  DONE 2026-12-15 (Saidev: "much better"): review length redesign. The design-review skill now gives one HTML screen plus a builder detail file; Terra checked it in Edge at 1366 px.
  Later: a chat note when new blog posts arrive; the design review as a check before publishing (CI/CD).
- Tabular Editor blog scan: titles of the whole blog index first (https://tabulareditor.com/blog), then read only the posts for the current visuals (cards, line, bar, interactivity, best practices). Global home: `~/.claude/references/pbi-visual-sources.md`. Pointer line added to the Power BI rules file on 2026-12-13.
- Report validation runner and results page (Saidev, 2026-12-13: "do it later or test it for another report", to save tokens). Parked, PROPOSED to resume on the next report. Ready to use: Codex brief `docs/report-build/43_validation_runner_brief.md` (lint PASS) and spec `scripts/validate/specs/sales_review.spec.json` (SQL numbers). Proof that the manual check works: `docs/proofs/validation/README.md` (20 of 20 numbers match). Next step when resumed: send the brief to Codex, run live, review, commit.
