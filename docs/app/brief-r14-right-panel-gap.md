# Brief r14: close the blank gap inside the right panel (Codex Terra)

Folder: apps/bundle-explorer-fabric (branch feature/10-bundle-explorer). Read docs/app/r10-handoff.md first. You do not deploy, sign in, push, commit or install packages. Deadline: 15 minutes.

Skill list (own skills, plugins, project skills):
- USE impeccable: balance the panel, keep it calm and readable.
- USE test-driven-development: failing check first, then the code.
- SKIP shadcn, security-and-hardening, frontend-ui-engineering: not needed.

Test count: before = 129 passed in 15 files. Report the real count before and after.

Problem (owner, 2026-12-20, "this looks half done"): at 1366 px wide, all countries, compare on, the right panel "Buyer returns" has about 170 px of blank space between the Pin as proposal button and the small-group caution line at the bottom of the panel. The two columns end at the same line (the layout check passes), but the panel content stops early, so it still looks unfinished. In Grid view the gap is smaller.

Fix round:
1. Make the right panel use its height with content, not stretch: scale the two ring gauges up with the available column height (for example up to about 190 px), and put the caution line directly under the Pin button with normal spacing (not pushed to the panel bottom). If space is still left, add spacing between the title block and the rings, not empty space at the bottom.
2. Check at 1366 px wide in Edge (Playwright, e2e/r10-layout.mjs or a new check next to it), Flow and Grid, compare on and off, 90 and 180 days: the gap from the last visible content in the panel to the panel bottom is at most 60 px. The rings must not overflow their column at 1024 px (stacked layout) or at 390 px.
3. Keep every number, label and the closed help box as is. Keep reduced-motion handling unchanged.
4. Tests: one test or Edge check that measures the gap and fails before the fix.

Gates before you stop: npm run test, typecheck, build and lint pass (from apps/bundle-explorer-fabric), results quoted. Existing layout check still passes. No em dashes. No employer name, email or id in files you write.
Append a short section "r14 gap" to docs/app/r10-handoff.md with the changes, the measured gaps and the test counts. Do not commit.

Motion: nothing new is built. No click check applies, with reduced motion on or off.
