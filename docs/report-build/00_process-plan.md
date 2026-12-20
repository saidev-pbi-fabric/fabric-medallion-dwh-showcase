# Power BI report build: process plan (draft 2026-12-11)

Status: draft for discussion. Nothing is built. The report build stays paused until Saidev says "do it".

Goal: build the Step 6 report page by page against a locked reference, with Claude directing Codex, and write the process down so Section 2 (and an interview) can reuse it.

## The flow

```
Phase A  Lock the reference (one contract per page)
   |
Phase B  Choose the build toolchain (decision gate)
   |
Phase C  Learn from past builds
   |
Phase D  Write the process and the quality bar
   |
Phase E  Pilot: page 1 only, build and compare
   |
Phase F  Pages 2 to 4, one at a time
   |
Phase G  Fabric app, write-up, Notion page, PR
```

Each phase ends with a gate. The next phase starts only when the gate passes.

## Phase A: lock the reference

Problem today: three documents disagree.
- The approved mock-up has 4 pages: Summary, Growth, Customers, Customer detail.
- `docs/mockups/redesign_brief.md` still describes 6 pages plus a tooltip page.
- The paused draft `scripts/06_semantic/build_report.py` uses a third layout: Overview, Products, Markets, Customers.

What we make: one machine-readable contract per page, for example `docs/report-build/contract/page-1-summary.json`. For each visual it records:
- the Power BI visual type
- the measures and fields
- the filters and slicer interactions
- the layout box (x, y, width, height on the 1280 x 720 canvas; the mock-up already holds these)
- each expected value, with the DAX query that produces it

The mock-up, the Codex build brief and the tests all read from this contract, so a test can fail when a visual differs from it.

The spec is one source (Saidev's yes, 2026-12-11). A script makes three outputs from it, and nobody edits them by hand:
- a build page (HTML) that shows only what Power BI must draw, with exact sizes and colours
- the Power BI theme file
- the work order for Codex, one page at a time
The current mock-up stays as the business page with the questions and answers. It does not guide the build.

Tasks:
1. Audit the mock-up visual by visual: does the measure exist, does the number match a live DAX query, can a native Power BI visual draw it?
2. Fix the mock-up where it is wrong, then freeze it (git tag).
3. Retire the 6-page brief so no agent receives it again.
4. Decide what happens to the paused draft (keep as input, or delete). Needs Saidev's yes.

Gate A: every visual on 4 pages has a contract row, and every expected value came from a live DAX query.

### Phase A progress (2026-12-11)

Scripts: `scripts/06_report/01_extract_mockup_readonly.py` reads the mock-up. `scripts/06_report/02_check_mockup_numbers_readonly.py` checks each number against the live model.

Result [live]: 16 of 16 checks pass. The numbers on all 4 pages (monthly sales and orders, cards, waterfalls, bubble chart, top product, age bands, Pareto point, customer header) match the model.

Limit of this check: it finds each number on the right page, not inside the right visual. Two values swapped between years would still pass. The per-visual check comes with the spec files.

Independent review (Codex, read-only) found 7 issues. Fixed: partial matches such as 294 inside 13,294, an old extract passing against a new mock-up, hard-coded country totals, an empty result passing, and a wrong date column in the order query. Open: only the first row of the top 10 and top 8 tables is checked, and the order amounts are checked as a sum only. Both close when the placeholder rows get real values.

Findings to fix in the mock-up or the model:
1. Page 3: customers AW00012301 and AW00012132 tie at 13,294 sales. The visual needs a sort tie break, or the order may differ from the mock-up.
2. Page 4: the spec says `Sales[Order Number]`. The model column is hidden and named `order_number`. Add a visible column or change the spec.
3. The spec tables on pages 1 and 3 still say "planned model measure" for Buyers Prior Year, Sales per Order Prior Year and the Pareto rank table. All three exist in the model now.
4. Pages 2 to 4 hold 78 table cells that say "from model" (p2 36, p3 21, p4 21). They need real values from the live query before the mock-up can be the reference.

Fix status (2026-12-11, later):
1. Tie break: fixed in the mock-up (sales descending, then Customer Number ascending). The Power BI visual still needs a sort measure for the same order.
2. Order Number column: fixed with Saidev's yes (2026-12-11). Sales[Order Number] is now visible in the live model (the old hidden column `order_number` was renamed and unhidden, so 3 DAX references were renamed too). Upload succeeded, refresh Completed, 49 of 49 model tests pass, and the mock-up check confirms the column is visible.
3. "Planned" wording: fixed (3 cells).
4. Placeholders: the 78 table cells and the page 4 chart are filled with live values (`03_fill_mockup_placeholders_WRITE.py`). Still open, not table cells: the Pareto curve shape and the two average-line labels on the bubble chart still say "from model".

The check now covers every row of the top 10, top 8 and order tables, in order, and signed waterfall changes. 16 of 16 pass. A second Codex review found 6 more points. Fixed: signed deltas, no snapshot write after a failed query. Skipped for now: hash check of the extract (one machine, time stamps are enough), and the basket and tooltip percentages (they join the per-visual spec check).

Not done yet: the Pareto curve and the average labels (open decision D4 in the spec).

## Phase B: choose the toolchain

Options to compare (facts checked 2026-12-11):

| Option | State on this machine |
|---|---|
| Microsoft `powerbi-report-cli` skill + `powerbi-report-author` CLI | skill on, CLI 0.1.4 installed |
| Community `reports` and `pbip` plugins + `pbir` CLI | plugin off, `pbir` not on PATH. Licence is non-commercial: blocked for client work, may be fine for this personal project (to check) |
| `pbi-cli` (`pbi.exe`) with the `power-bi-pages` skill | installed |
| Our own script writing raw PBIR JSON (`build_report.py`) | draft exists, not validated |
| Simplify: build by hand in Power BI Desktop, use agents only to check | always possible |

Compare on: validation built in, Direct Lake binding, screenshot or render support, how well Codex can drive it from a written brief, licence, and the interview story.

Test both skill sets on page 1 and page 4 (Saidev's yes, 2026-12-11). Page 1 is the easy page. Page 4 is the hardest: drill-through, hidden page, back button. The decision is made on this test, after Phase A locks the page 1 spec.
- Setup: two scratch branches, one per skill set, same spec for page 1 and page 4. Nothing is merged from them.
  - Branch 1: Microsoft `powerbi-report-cli` skill with `powerbi-report-author`.
  - Branch 2: Data Goblin `reports` plugin with `pbir` and its design and format skills. First re-check the `pbir` licence for a personal project.
- Each branch is built the same way: Claude writes the work order, Codex builds the page.
- Score both on the same bar: schema validation passes, no duplicate visuals, visual types and positions match the spec, every number matches the model, a dev-publish screenshot looks right, and the number of fix rounds needed.
- Also record: setup effort, how well Codex follows the skill, and what Saidev can explain in an interview.
- Where each skill is used afterwards (design rules, file format, validation, review) is written into `PROCESS.md` from the result.

Gate B: options file reviewed by `python ~/.claude/scripts/design_review.py <options.md>` (Codex adversarial review), then Saidev picks.

## Phase C: learn from past builds

A read-only survey of earlier report builds (outside this repo, 2026-12-11) found:

- A mock-up-first process already exists in draft: HTML mock-up, a mock-up review, a build with measured coordinates, then a screenshot compare. It was proven on one report only. Phase D should start from it, not from a blank page.
- Tools used: first `pbi-cli`, later the Microsoft report skills with `powerbi-report-author validate`, plus manual steps in Desktop (bookmarks, bookmark navigator).
- Number checks were hand-made: a SQL reconciliation file per report, with no skill. It found 1 hidden bug in 36 measures.
- Defects that validate and screenshots missed, but a person found in live Desktop: a white-on-white slicer popup, clipped KPI labels, missing table row banding.
- A cloned page held 16 duplicate visuals stacked on top of each other. Validate and screenshots looked clean.
- Layout numbers copied from another report caused misalignment. Canvas height drifted (1410 vs 1424).
- Stale checklists nearly added a slicer nobody asked for.
- Mock-up defects (scrollbar, legend clutter, a column-name mismatch) were found only after the build.
- Bookmark navigator edits in the files do not stick. Desktop rewrites them.

What this changes in the plan:
1. Phase A review catches mock-up defects before the build, not after.
2. The bar adds a duplicate-visual check (two visuals with the same box and fields fail).
3. Layout comes only from this mock-up's contract, never from another report.
4. Each page keeps one short live check in Desktop by Saidev, because tools missed real defects.
5. The number check becomes a repeatable script that reads the contract, not a hand-made file.
6. Bookmarks, if any, are a Desktop step by hand.

## Phase D: write the process and the quality bar

Two files:
- `docs/report-build/PROCESS.md`: the repeatable steps, who does what (Saidev, Claude, Codex), and which skill each step loads.
- `docs/report-build/CONSTRAINTS.md`: the quality bar, written with the constraint-driven-development skill so agents cannot lower it quietly.

Proposed bar (to agree):
- Numbers: every visual value equals the contract value. Zero tolerance.
- Structure: visual count, visual types and titles equal the contract. Position within 8 px.
- Report layer, not only model layer: read what the rendered visual shows (visual text or the visual's own query). A DAX check alone proves the model, not the visual.
- No pixel compare between the mock-up and Power BI. HTML and Power BI never match pixel for pixel. Pixel compare stays for stage vs stage (DEV vs QA).
- Validation: `powerbi-report-author validate` passes (or the chosen tool's validator).
- Design: theme from the signature design system, fits 1366 px, no sideways scroll.
- Review: an independent review before every commit.

## Phase E: pilot on page 1 (Summary)

```
Claude writes the work order from contract page 1
   |
Codex builds the page on a feature branch
   |
Claude validates: schema, structure, numbers (both layers)
   |
Screenshot checkpoint (Saidev's yes, 2026-12-11):
publish to dev, Playwright screenshot of the page,
compare with the build page and the spec.
A script does this, so it needs no person.
Not built yet: Phase D writes the script.
   |
Independent review, then commit
   |
Retro: change PROCESS.md before page 2
```

Gate E: page 1 passes every line of the bar, and the retro changes are in PROCESS.md.

## Phase F: pages 2 to 4

Same loop as Phase E, one page per loop. The drill-through page (Customer detail) needs an interaction test, not only a number test.

## Phase G: finish

Fabric app, Prep data for AI in the service, live query timing, Notion Step 6 page, PR from `feature/06-semantic` into `dev`.

### Showcase on GitHub (Saidev, 2026-12-11)

The workspace and its data stay private. GitHub shows our work (SQL, notebooks, pipeline logic, model files, tests, scripts, report files) plus screenshots of what ran in Fabric.
- Screenshots: one set per layer (source, bronze, silver, gold, semantic model, the 4 report pages, the app). Each is cropped to the content. No workspace name, web address, user name, email or company name.
- Config file: scripts read workspace, model and item ids from a local config file that git ignores. The repo holds an example file with empty values.
- Clean public copy: old commits still contain ids. At the end, export a fresh copy with the ids removed, run the leak scan, then publish that copy. The earlier hackathon repo used the same approach.
- The report page screenshots from the dev publish check (Phase E) double as showcase images, so capture them clean from the start.

## Interview story (what this process shows)

- A locked, testable reference before any build.
- A tool choice made on evidence and reviewed by a second model.
- Codex builds, and a separate review plus the contract tests decide if the page is done.
- Lessons fed back after each page, so page 4 costs less than page 1.

## Open decisions

1. Phase A first: agree that the contract per page is the reference. (Item 1)
2. Phase B: which toolchain. (after Phase A)
3. Paused draft: keep as input or delete. (Saidev's yes needed)


## Spec built for all 4 pages (2026-12-11, Saidev's yes)

Files in `docs/report-build/contract/`: `report_spec.json` (machine-readable) and `report_spec.md` (short tables, generated). Script: `scripts/06_report/04_build_report_spec_readonly.py`. Nobody edits the outputs by hand: change the mock-up or the model, rerun the scripts.

Result [live]: 27 spec entries on 4 pages, 19 with checked numbers. The generator fails on a missing mapping, a field that is not in the model, an old measure name, a box that leaves the canvas, or boxes that overlap.

What the generator found: the mock-up said `Date[Month]` (not in the model) and `Sales PY` / `Orders PY` (the measures are called Sales Prior Year and Orders Prior Year). Both are fixed in the mock-up. Page 4 also had a text box with no spec row. It is added.

An independent Codex review (read-only) listed gaps. Acted on: field names checked against the model, no cut-off text, a header subtitle per page, one id per card, geometry check, no output file after a failed check, waterfall totals and bubble average lines as expected values. Moved to open decisions: item D6 (behaviour questions the build test must answer). Skipped for now: sparkline series numbers, Pareto points beyond 20%, customers ranked 9 to 100, an interaction matrix. They need the build tools first.

Open decisions in the spec (need Saidev before the build): D1 page navigation, D2 fonts, D3 tie-break sort measure, D4 unchecked chart shapes, D5 tooltip page, D6 behaviour to settle in the build test.


## Decisions so far (Saidev, 2026-12-11, discussion in chat)

Group 1, look and feel:
1. Page navigator in the header of pages 1 to 3. Page 4 stays hidden and keeps its Back button.
2. Segoe UI for headings and body text, in the mock-up and the report.
3. Drop the tooltip page. The bubble chart uses the standard tooltip with Sales, Buyers, Sales per Buyer and the year change.

Group 2, fixes:
4. Accept the tie order in the customers table. No sort measure. A test compares tied customers as a group. Checked [live]: 10 tied pairs in the top 100, and rank 100 (8,235) differs from rank 101 (8,228), so the same 100 customers always show.
5. Redraw the Pareto curve (every 5%) and the bubble average lines from live model values.

Group 3, behaviour questions: left to the page 1 and page 4 build test. Not yet decided.

Mock-up batch done (2026-12-11, Saidev's yes), commit 1bee6cf, provisional tag `mockup-locked-2026-12-11` until the Codex review of that commit is read:
- Navigator, Segoe UI and the dropped tooltip page: `scripts/06_report/06_apply_look_decisions_WRITE.py`.
- Pareto curve (22 points) and bubble average lines (2,851 buyers, 977 sales per buyer) redrawn from live values: `scripts/06_report/05_redraw_shapes_WRITE.py`. The old average lines were already in the right place. Only their labels said "from model".
- Checks [live]: all number checks pass, including the 21 curve points and the two average labels. Spec generator prints SPEC OK. No "from model" text is left in the mock-up. Opened in Edge at 1366 px and looked at.

Open: group 3 (D6), left to the page 1 and page 4 build test. Next: Phase B, the two-tool test.

Decision (Saidev, 2026-12-11): drop arm F (manual edits, no skill) from all further runs. Its page 1 build and round 2 are kept only as a baseline. Page 4 runs on one arm only: the winner between A (Microsoft skill) and C (Data Goblin skills with the `pbir` CLI), chosen on the page 1 scores. Test reports stay in the dev workspace until Saidev says to delete them.
