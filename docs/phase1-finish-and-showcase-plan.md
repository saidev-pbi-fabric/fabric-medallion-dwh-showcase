# Phase 1 finish and showcase: revised next steps

Date: 2026-12-14. Status: order CONFIRMED by Claude as fresh eyes at Saidev's request (see section 2b). Saidev may still change it. This file replaces the "Stage 2 later" idea in `ROADMAP.md` sections 2 and 4.
Rule: generic names only. No employer names, no workspace IDs, no secrets. Showcase uses screenshots only (CLAUDE.md).

## 1. What changed

Saidev's words (2026-12-14):
- Phase 3 (showcase) must also happen after Phase 1, not only after Phase 2.
- The showcase must cover the spec-driven approach we decided: Claude plus Codex, spec-driven development, the process we followed, and anything else that proves it.
- One overview of what was done and how, drawn with Archify.
- The Fabric app is still pending in Phase 1 and must be finished properly.

So Phase 1 now ends with a launch, not with Step 8 alone.

## 2. Design choice (design gate)

Option A: Phase 1 launch now, Phase 2 adds a "version 2" update to the same repo and site. PROPOSED pick: one story, matches the decision in `docs/showcase-repos-plan.md` section 5 (one repo, two versions).
Option B: skip the Phase 1 launch and show everything after Phase 2. Rejected: the proof stays hidden for a long time, and Phase 1 is already finished work.
Option C: launch Phase 1 without the Fabric app, add the app as v1.1. This was the earlier proposal. Saidev now wants the app inside Phase 1, so it is not the pick. It becomes the fallback if the app SDK blocks us.
What would change the pick: the app SDK being unavailable or too costly (then C).

## 2b. Fresh-eyes decision (Claude, 2026-12-14, Saidev asked Claude to decide)

The order below is CONFIRMED with three changes:
1. SDK research starts now, in parallel with Step 8. It only reads documents, so it cannot disturb Step 8.
2. The app only READS `sm_dwh_sales`. No model change while Step 8 evidence is being captured, because every Step 8 proof is bound to the model as it was at clean run 1. A model change would break that binding and force a repeat run.
3. A go or no-go after the SDK research. If the SDK blocks us or costs too much, launch Phase 1 without the app and add it later as v1.1 (the fallback in section 2, option C). We do not stall the launch on the app.
Also: the Step 8 night run (03:15) waits one night. Work on the app and the process repo happens during that wait, so the wait costs no time.

## 3. The order (Phase 1 finish)

1. Step 8 tests and evidence. In progress. Plan revised and reviewed (`docs/step8_plan.md`). Needs Saidev's approval of the measure matrix, then the runs.
2. Fabric app (old step 6b). It is built ON THE EXISTING SEMANTIC MODEL `sm_dwh_sales` (Saidev, 2026-12-14). No new data, no new model, no new gold table. The app reads the model that the Sales Review report already uses. If the app needs a measure the model lacks, that is a separate request that needs Saidev's yes. First a live lookup of the SDK Saidev called "Rayfin": what it is, what it needs, its limits and cost (Microsoft Learn, through Codex). The SDK may be React based (Saidev's guess, not checked). Then the app rule: one written spec, one build, one fix round (Saidev wants no long iteration like the report). The visual is picked from what the SDK can really do, something Power BI cannot do, for example an animated map or a flow. Then a check and a proof screenshot. Done means: the app opens on `sm_dwh_sales`, shows something the report cannot, and has a proof file.
3. Close-out C1 to C3 from `PLAN.md`. C1: resolve the four "unclear" gap rows. C2: one evidence index that links cold reviews, lessons log and proof screenshots. C3: agree the showcase repo plan. Saidev's view (2026-12-14), which corrects the earlier split: Repo A is the build (pipeline, model, report, app, tests, proof). Repo B is the process: how Claude and Codex worked together, how we did spec-driven work, testing and evaluation, and the rules that keep quality up. The spec-driven story goes in Repo B.
4. Process overview. One Archify diagram of the whole flow, in `docs/diagrams/`, with the standard exports. It shows two things: the data flow (files, bronze, silver, gold, pipeline, model, report, app) and the working flow (spec, work order, Codex build, cold review, proof, lessons log). Plus a short page on the spec-driven approach: what we followed, what we did not (tests were written beside the code, not before it), and what Phase 2 changes.
5. Scrub and push scan. The workspace id appears in 55 tracked files. Replace or remove it before anything goes public. Scan for client data, employer names and secrets. Saidev checks his employment agreement before the first public push (his own action).
6. Phase 1 showcase, in this order: GitHub repo or repos (README with screenshots), GitHub Pages site, Notion page, LinkedIn post, short video. Pre-launch checks are in `ROADMAP.md` section 10.
7. Phase 2 starts. After it, a smaller showcase update: only what is new in version 2.

## 4. What the showcase must say

- The build was made with Claude Code and Codex, under control: spec first, human approval gates, a fresh reviewer on every plan, proof for every claim, a lessons log.
- Honest limits: spec-driven tests were written beside the code in Phase 1, full rebuild-from-raw was not drilled, row-level comparison and access controls were out of scope (Step 8 owner answers 5 and 7).
- Not a copy of the course: our own gold design, our own checks, our own failure drills.

## 5. Open items for Saidev

- D1: Do the Fabric app first (step 2), then the showcase? PROPOSED yes, so there is one launch.
- D2: Timing of the first public push. Needs his employment agreement check. PROPOSED: decide after step 5.

## 6. Not decided here

Post wording, video length and tooling, the site design. Each gets its own brief at step 6.
