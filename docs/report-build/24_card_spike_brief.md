# Card spike brief: find a card form that renders the change value and a trend line

Goal: find ONE working JSON form for the new card visual (`cardVisual`) that shows, in the rendered Power BI report: the full number, the label, a green change value, and a small trend line (sparkline). We then reuse it for all 4 KPI cards. This is a spike in a scratch copy. It is not a layer. No layer record, no layer check.

Real project practice (Saidev, 2026-12-07): build and review as a real project would. Where the course simplifies, say so in your notes.

## Why

Build 1 built the Sales card twice. In the published report it shows the number and the label, but NOT the green change value, and no trend line. In the current file, `referenceLabel` holds a measure under `objects` (see `docs/report-build/card_spike/rpt_card_spike.Report/definition/pages/summary/visuals/p1-sales-card/visual.json`). That is probably the wrong place: a reference label should be a field in `queryState`, not a property value. The Microsoft validator rejected `TrendVisualCategory` / `TrendLine` as unknown roles in earlier tries. Find the real role names and objects.

## Work only here

`docs/report-build/card_spike/rpt_card_spike.Report` (a copy of the report). Change nothing outside `docs/report-build/card_spike/`. Do not touch `fabric/`.

## Sources to read (in this order)

1. `~/.claude/skills-for-fabric/plugins/powerbi-authoring/skills/powerbi-report-cli/references/authoring/` : `card.md`, `card-part-02.md`, `card-part-03.md`, `kpi.md`, `formatting-overview.md`, `expressions.md`.
2. `~/.claude/plugins/marketplaces/power-bi-agentic-development/plugins/reports/skills/` : `pbi-report-design/references/cards-and-kpis.md`, `modifying-theme-json/examples/visualTypes/kpi.md`, and any card example under `pbir-cli` or `create-pbi-report` (read only, do NOT run the `pbir` CLI).
3. The tool: `powerbi-report-author catalog describe cardVisual`, `formatting list-objects cardVisual`, `formatting describe-object cardVisual <object>` for objects with reference, callout, trend or sparkline in the name.
4. Microsoft Learn (you have the Learn MCP): search for the PBIR card visual reference labels and the new card visual JSON.

## Build up to 3 card variants in the scratch report

Replace the single `p1-sales-card` by up to 3 test cards on the Summary page, each 303 x 88 px, stacked at y 62, 160 and 258, x 16, named `spike-a`, `spike-b`, `spike-c`. Each variant tries a different form. Each must, if possible, show:
- main value Sales for year 2013 (visual filter `Date[Year]` = 2013), full number, expected 16,344,878
- label `Sales 2013`
- change `+179.8% vs 2012` in green `#0f7a5c`, from measure `Sales YoY %` (fields come from `fabric/sm_dwh_sales.SemanticModel/definition/`)
- sparkline over `Date[Month Start]`
One border only: 1 px `#d9d9dd`, radius 8, white fill.

Validate every variant with `powerbi-report-author validate docs/report-build/card_spike/rpt_card_spike.Report`. Prefer forms that pass. If a form is rejected, note the exact code and say whether the renderer might still accept it.

## Output (write `docs/report-build/card_spike/NOTES.md`)

- For each variant: what it tries, the validator result, the source rule or example it follows (quote the file).
- Your best guess for the one form that renders everything, and why.
- Anything you could not find.

## Rules

1. Never run bare `python` or `node`. Write script files and run them by path. Do not commit.
2. Do not run any publish or screenshot step. Claude does that.
3. Stop after 30 minutes and write NOTES.md with what you have.
