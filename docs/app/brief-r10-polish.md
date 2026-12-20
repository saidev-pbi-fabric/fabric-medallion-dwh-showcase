# Brief r10: final polish of the Bundle and Return Explorer (Codex Terra)

Folder: apps/bundle-explorer-fabric (branch feature/10-bundle-explorer). Plan with Done-when lines: PLAN-final-polish.md, Steps 1, 2 and 3. Read it first.
You do not deploy, sign in, push or install packages. Deadline: finish within 35 minutes.

Skill list (own skills, plugins, project skills):
- USE impeccable: trim text, balance the layout, polish. Apply it to the explorer only.
- USE test-driven-development: write the failing test first for every change, then the code.
- USE shadcn, rules only (skills/shadcn/rules: forms, composition, styling): closed-by-default help box, a toggle group for few choices, drawer with a title and focus handling. Install nothing. The explorer is plain TypeScript with D3 inside a React shell.
- SKIP security-and-hardening, frontend-ui-engineering, browser-testing-with-devtools: not needed for this round.

Test count: before = 123 passed in 15 files (last verified run). Report the real count before and after. After must be higher.

Facts: the explorer is in packages/frontend/src/explorer/ (main.ts, shell.html, funnel.ts, flow.ts, data.ts, drawer.ts, style.css, specs). Saved decisions carry windowDays and may hold 30 or 60 (old test rows). The app default window must become 180.

## Task 1: keep only the 90 and 180 day windows
- Return-window picker shows exactly two options, 90 and 180. Default is 180.
- Old saved decisions with 30 or 60 must still load and display (do not drop rows, do not crash). Keep summarize() able to read all four windows if the saved evidence needs it; only the picker and the default change.
- Test: exactly two options, 180 selected at start; an old row with 60 days still renders.

## Task 2: trim text, clear compare, full-width evidence row
- Each of group size, full follow-up and came back appears once in the right panel. Remove repeats between the circle caption, the blue box and the bars.
- "How to read this" is a closed-by-default disclosure. A short caution stays visible in the panel: small groups (for example fewer than 100 eligible buyers) are a lead, not proof. Say "small group" with the count.
- Mountain + Helmets and "Add-on only" sit side by side with matching labels, the same scale and the same eligible and came-back counts.
- Put the evidence bars and their explanation in one block across the full width under both columns, so the left and right columns end close together.
- Drawer: it has a visible title, focus moves into it on open and back to the button on close, Escape closes it, tabs keep their roles.
- Layout check: render the explorer locally at 1366 px wide in Edge (Playwright, channel msedge, headless). Use the in-memory DecisionStore (startExplorer takes a store). If a local render needs the signed-in shell, find the lightest way (for example a small test page that imports startExplorer with a memory store) and keep it in e2e/. Measure left and right column bottoms in Flow and Grid: within 120 px of each other. No page-level horizontal scroll at 1366 and 1024.
- Tests for text counts (each count once), closed disclosure, drawer title and Escape.

## Task 3: readable thin ribbons
- Every ribbon in the flow is at least 3 px tall. Larger ribbons stay proportional to orders. Labels and tooltip keep the true order count (for example 67 orders for Bike Stands).
- Test the minimum and the proportional case in flow.spec.ts.

## Gates before you stop
- npm run test, typecheck, build and lint all pass (run them from apps/bundle-explorer-fabric; use the workspace scripts that exist). Quote each result.
- No change to Decision.ts or the data policy. No new packages.
- Keep the text free of em dashes. No employer name, email or id anywhere in files you write.
- Write a short handoff: docs/app/r10-handoff.md (what changed per task, test counts before and after, the layout numbers you measured, anything you could not do and why).
- Do not commit. Claude reviews and commits.
