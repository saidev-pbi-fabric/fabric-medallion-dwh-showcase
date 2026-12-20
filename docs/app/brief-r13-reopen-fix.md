# Brief r13: fix from the independent review (Codex Terra)

Folder: apps/bundle-explorer-fabric (branch feature/10-bundle-explorer). Read docs/app/r12-codex.log (the last review text) and docs/app/r10-handoff.md first. You do not deploy, sign in, push, commit or install packages. Deadline: 15 minutes.

Skill list (own skills, plugins, project skills):
- USE test-driven-development: failing test first, then the code.
- SKIP impeccable, shadcn, security-and-hardening, frontend-ui-engineering: a small bug fix only.

Test count: before = 128 passed in 15 files. Report the real count before and after. After must be higher.

Fix round, two findings (from the review of commits 99537bd and the one after it):
1. Reopening an old saved decision whose window is 30 or 60 days (not in the picker) leaves both radio buttons unchecked and takes both out of the Tab order (main.ts, around line 43). Fix: the picker stays keyboard reachable (the first radio stays in the Tab order when none is checked). Show a short note in the panel, for example "Saved decision window: 60 days", so the user knows the chart uses that window. Choosing 90 or 180 afterwards works normally. Test: reopen a 60-day row, assert no radio is checked, one radio is tabbable, the note shows, then pick 180 and the note goes away.
2. The history label "Returned at any later date" (main.ts, around line 344) can imply returns after the data cutoff. Change it to say it counts returns up to the data cutoff, in plain words (for example "Returned by the data cutoff"). Update every test that holds the old label.

Gates before you stop: npm run test, typecheck, build and lint pass (run from apps/bundle-explorer-fabric), results quoted. The existing Edge layout check (e2e/r10-layout.mjs) must still pass. No em dashes. No employer name, email or id in files you write.
Append a short section "r13 fix" to docs/app/r10-handoff.md with the changes and test counts. Do not commit.
