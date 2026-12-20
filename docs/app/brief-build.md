# Codex brief: build the Bundle and Return Explorer (spec, mockup, thin local app)

Real project practice: build and review as a real project would. Where you simplify, say so in the handoff.

Work only inside this worktree folder. Touch only: `docs/app/`, `apps/bundle-explorer/` (except `data/snapshot.json`, which is read-only input), and `PLAN-bundle-explorer.md` (tick boxes only). No Fabric connection, no sign-in, no deploy, no git push, no git commit. Do not touch any other folder.

## Inputs
- `PLAN-bundle-explorer.md`: steps 2 and 3 are yours. Meet every "Done when" line.
- `docs/notes/Fabric_App_Proposal_Bundle_Explorer.md`: the idea, screen sketch, demo clicks, numbers and limits.
- `apps/bundle-explorer/data/snapshot.json`: aggregate data. Fields: `bike_orders` (year, country, bike, orders), `pairs` (year, country, bike, addon, orders, sales), `journeys` (first_year, country, kind = basket|pair|bike, key1, key2, buyers, came_back, later_bike, eligible90, back90), `model_totals`, `model_totals_year`, `meta`. Country values include "n/a".

## What to build
1. Step 2: write `docs/app/bundle-explorer-SPEC.md` and `docs/app/bundle-explorer-TASKS.md` following the agent-skills `spec-driven-development` and `planning-and-task-breakdown` skills. Small tasks, each with "Done when".
2. Step 3a: `apps/bundle-explorer/mockup.html`, one self-contained page (D3 from a local copy or inline, no CDN at runtime is preferred; if you use a CDN, say so), with the snapshot embedded, showing the full journey.
3. Step 3b: thin app in `apps/bundle-explorer/` with Vite + TypeScript + D3 (add other small libraries only if they clearly help, and say why). Screens:
   - Header: title, Year control (2011, 2012, 2013; default 2013), Country control (All plus countries; default All).
   - Left: bundle grid. Rows = add-on subcategories, columns = Road, Mountain, Touring bikes. Cell = share of that bike's orders that also held the add-on (pair orders / bike orders). Colour scale by share, value label in each cell, keyboard focusable cells.
   - Right: return flow for the selected cell. Shows 2013-style first-order cohort for the selected year: buyers whose first order held the pair, came back (later date), later bike purchase, and the 90-day fair window (back90 of eligible90). Draw it as a D3 flow (Sankey-like links or stacked bars, your choice, explain it). Default selection: Touring Bikes + Helmets.
   - A "Compare: add-on only first orders" toggle that shows the basket cohort "Add-on only" beside the selected cell.
   - Footer note on limits: data ends 2014-01-28; "later order" means a later date; sample dataset.
   - KPI strip from `model_totals`: Sales, Orders, Buyers, New Buyers for the selection.
   Year and Country changes update every view. Country "All" sums countries.
4. Tests (`npm test`, Vitest): write the number tests first (test-driven-development skill), then build until they pass. Required asserts (2013, All countries): new buyers 12,521; Touring + Helmets attach 41.1% (one decimal); add-on-only 90-day return 11.0% = 819 / 7,446; add-on-only later_bike 0; Touring + Helmets pair cohort 304 buyers, 0 came back. Put the data logic in plain TypeScript functions separate from D3 drawing so it is testable.
5. Design: Cohere light theme from `~/.claude/skills/signature-design-system/SKILL.md`. Clean, calm, distinctive; no page-level horizontal scroll at 1366 px; respects prefers-reduced-motion (no motion when it is on; short transitions when off). Accessible: labels, focus states, non-colour cues.
6. `apps/bundle-explorer/README.md`: what it is, how to run (`npm install`, `npm run dev`, `npm test`, `npm run build`), data source, limits.

## Skill list (use or skip)
- USE agent-skills `spec-driven-development`, `planning-and-task-breakdown`, `test-driven-development`, `incremental-implementation` (read each SKILL.md under `~/.claude/plugins/cache/addy-agent-skills/agent-skills/0.6.10/skills/<name>/`).
- USE `signature-design-system` (theme).
- USE `animation-vocabulary` only if you add transitions; keep them short.
- SKIP `frontend-ui-engineering` unless stuck on layout; SKIP Fabric skills (no Fabric work); SKIP Power BI skills.

## Rules
- Never run bare `python` or `node`, or any interactive program. Use npm scripts and script files.
- No em or en dashes in any text. No absolute paths or IDs in files.
- Click check for motion: verify the views with reduced motion on and off (state in the handoff how you checked).
- If `npm install` fails, find the cause and fix it; do not give up after one try.

## Done when
- Every Done-when line of PLAN steps 2 and 3 is met, and you ticked them.
- Stdout ends with: tasks done count, `npm test` result line, `npm run build` result line, anything simplified, and anything not done.
