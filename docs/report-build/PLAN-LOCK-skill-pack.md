# Locked plan: Power BI skill pack (2026-12-15)

Locked by Saidev, 2026-12-15 ("I will go for lunch and I want u to do the work"). Claude orchestrates; Codex does the work (Luna reads, Terra visuals and screenshots, 6.2 Sol builds). Claude runs the steps in order and stops only on a failure it cannot fix after fix rounds. Parked: template package (`reference/parked_template_package.md`), after these steps.
Not agreed yet (default used): the mock review format shown in chat on 2026-12-15 is the default output format of step 3. Saidev reviews it after lunch.

## Step 0: Done-criteria system (global)
Every planned task (3 or more steps, or over 1 hour) gets "Done when" lines per step; a checker refuses a plan without them; each step writes its own goal file; the commit review grades that goal, not a stale project goal.
Done when:
- A plan checker prints PASS on this file and FAIL on a plan with a step missing "Done when" (self test PASS).
- The commit review uses a fresh step goal file (`.goals/CURRENT.md`, under 24 hours old) before `REVIEW-GOAL.md` (self test PASS).
- A hook runs the checker when a plan file is written, and the weekly runner runs both self tests.
- The global rules file and the checklist skill state the rule.

## Step 1: Gap read
Done when:
- A file lists every requirement of the parked design-review prompt as covered, partly covered or gap against Kurt's `review-report` and `pbi-report-design`, each with a file and line reference.
- Claude spot-checks 3 references against the source files and they match.

## Step 2: Blog rules
Done when:
- Every unique post tagged Data Visualization, Dashboard Design or Power BI Report has 3 to 8 short rules with its link.
- The post count in the rules file equals the unique count from the blog index for those tags.
- Duplicate rules across posts are merged.

## Step 3: Design-review skill
Done when:
- A global skill `powerbi-design-review` exists with the 5 categories, 3 severities (Critical, Major, Minor), 3 stages, the agreed output sections, read-only by default.
- It points to Kurt's files, the blog rules and the gap file by path and copies none of Kurt's text.
- It separates verified findings, items needing a visual look, and business questions, and never claims a visual check from metadata only.
- The skill validator passes and an independent Codex review gives a verdict per criterion.

## Step 4: Edge test
Done when:
- A Codex Terra run takes a screenshot of one Sales Review page through the signed-in Edge profile, and the picture shows report content, not a sign-in page.

## Step 5: Test review on Sales Review
Done when:
- The skill produces a review of Sales Review naming real pages and visual ids from the PBIR files.
- At least 2 findings are checked against screenshots and match.

## Step 6: Router skill
Done when:
- A global skill lists every installed Power BI skill (own, Kurt's, Microsoft's, Tabular Editor) with when to use it.
- 5 sample tasks each route to the expected skill.

## Results (run 2026-12-15, Saidev at lunch)
- Step 0 DONE: plan checker, plan hook (blocked a bad plan live), per-step goal file, commit review prefers a fresh step goal. 4 self tests PASS, in the weekly runner. Built by Codex 6.2 Sol.
- Step 1 DONE: gap read, 45 requirements: 22 covered, 18 partly, 5 gap. 4 of 4 cited lines checked by Claude: match.
- Step 2 DONE: 19 unique posts (29 was the tag total with overlaps), 19 of 19 read by 3 parallel Luna runs, merged by Sol: 90 rules in `~/.claude/references/pbi-visual-rules.md`, 20 duplicates merged. Deviation: 1 post is product news with no rules (brief allowed it).
- Step 3 DONE: skill `powerbi-design-review`. Validator 0 errors. Independent Codex review: 11 of 11 pass rules PASS, 2 defects fixed. Deviation: the skill does not point to the project gap file (the skill is global; the gap file is project-specific).
- Step 4 DONE WITH CHANGE: the Codex sandbox blocks Node from starting Edge (Win32 error 5). Claude ran the screenshot command; Terra judged the picture (report content, 4 card values). A full Codex run needs the Codex sandbox off: Saidev to decide.
- Step 5 DONE: review of Sales Review: 0 critical, 2 major, 3 minor. Terra checked both majors against screenshots: both match. The 4 KPI sparklines are blank in the published report.
- Step 6 DONE: skill `powerbi-skill-router`, 56 skills listed (40 Power BI, 16 Fabric-only), all names resolve, validator 0 errors.
- Lessons: set the next step's goal in its own command, never with the previous commit (the review graded the wrong step); the Codex Windows sandbox cannot start Node or Edge, so Claude runs browser commands and Codex judges the output.
