# Brief r12: independent review of the polish commits (read only)

Review the diff of commits 99537bd and the commit after it (HEAD) in this repo: `git diff eea285e..HEAD -- apps docs/app PLAN-final-polish.md`. Folder: apps/bundle-explorer-fabric.
Skill list (own skills, plugins, project skills):
- USE code-review-and-quality: find real bugs in the diff.
- SKIP all build skills: this is a read-only review.
Test count: not applicable, read only. 128 passed before and after, no tests are changed by you.
Motion: nothing is built here. No click check applies, with reduced motion on or off.

Goal (grade each as PASS, FAIL or UNKNOWN with one line of why; ignore REVIEW-GOAL.md, it is about another task):
1. The return window picker shows only 90 and 180 days, default 180. Old saved decisions with 30 or 60 days still load and show.
2. The right panel shows each count once, the help box starts closed, and a small-group caution stays visible.
3. The evidence bars sit in one full-width row. Columns end at similar heights.
4. The decisions drawer has a title, moves focus in, closes on Escape and returns focus.
5. Every ribbon has a minimum height; labels and tooltips keep the true order counts.
6. Decision cards use short wording. Stored fields and CSV columns are unchanged.
7. No employer name, work email, workspace id or local path appears in added lines.
8. Nothing is pushed and no package was added.

Also list any bug, accessibility problem or test gap you see in the diff, with file and line. Say plainly if something is unclear. Write no files. Do not run npm, sign in, deploy or push.
