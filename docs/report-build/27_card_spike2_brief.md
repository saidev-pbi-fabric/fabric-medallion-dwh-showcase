# Card spike 2 brief: change value and trend line, from a proven pattern

Spike 1 (`docs/report-build/card_spike/NOTES.md`) found no working form. Since then we found how an earlier, working report built its card change value, and that the older `kpi` visual has a real trend line. Spike 2 uses both. This is a scratch test, not a layer: no layer record, no layer check.

Real project practice (Saidev, 2026-12-07): build and review as a real project would. Where the course simplifies, say so in your notes.

## Work only here

`docs/report-build/card_spike2/rpt_card_spike2.Report` (a copy of the report). Change nothing outside `docs/report-build/card_spike2/`. Do not touch `fabric/`. Do not run any publish or screenshot step: Claude does that. Never run bare `python` or `node`. Do not commit. Stop after 30 minutes and write notes.

## The proven pattern for a card change value (`cardVisual`)

An earlier working card (made in Power BI Desktop) has ONE measure in the `Data` role and builds each reference label (the change value) as entries in `visual.objects`, not in `queryState`. The key is the SELECTOR on every entry. Structure, with placeholders (`<T>` table, `<M>` the main measure, `<R>` the measure that feeds the label):

```json
"objects": {
  "referenceLabel": [
    { "properties": { "value": { "expr": { "Measure": { "Expression": { "SourceRef": { "Entity": "<T>" } }, "Property": "<R>" } } } },
      "selector": { "data": [ { "dataViewWildcard": { "matchingOption": 0 } } ], "metadata": "<T>.<M>", "id": "field-<uuid-1>", "order": 0 } },
    { "properties": { "backgroundShow": { "expr": { "Literal": { "Value": "false" } } } },
      "selector": { "metadata": "<T>.<M>" } }
  ],
  "referenceLabelValue": [
    { "properties": { "show": {..true..}, "valueFontColor": { "solid": { "color": { "expr": { "Literal": { "Value": "'#0f7a5c'" } } } } }, "valueFontSize": {..} },
      "selector": { "metadata": "<T>.<M>", "id": "field-<uuid-1>" } }
  ],
  "referenceLabelTitle": [
    { "properties": { "show": {..}, "titleContentType": {..}, "titleText": {..'vs 2012'..} },
      "selector": { "metadata": "<T>.<M>", "id": "field-<uuid-1>" } },
    { "properties": { "show": {..} }, "selector": { "id": "default" } }
  ],
  "referenceLabelDetail": [
    { "properties": { "show": {..false..} }, "selector": { "metadata": "<T>.<M>" } }
  ]
}
```

`<T>.<M>` is the query reference of the main measure (the same string the `Data` projection uses as its `queryRef`). The `id` is `field-` plus a new UUID, the same in every entry for one label. The earlier card has no sparkline. The current Sales card in the report has `referenceLabel` entries WITHOUT any selector: that is why the change value never rendered.

## Build up to 4 test cards in the scratch report

Replace the existing `p1-sales-card` by test visuals on the Summary page, x 16, each 303 wide, stacked below the title bar (y 62, 170, 278, 386, with the height you need):

- `spike-d`: `cardVisual`, measure Sales, visual filter `Date[Year]` = 2013. Label "Sales 2013", value 16,344,878 in full. Reference label from measure `Sales YoY %` with the pattern above: green `#0f7a5c`, format `+0.0%;-0.0%;0.0%`, title "vs 2012". Height 88.
- `spike-e`: same as `spike-d` but height 104 (the card guide says to add about 16 px for a reference label).
- `spike-f`: `kpi` visual (older visual with a trend line). Roles per `references/authoring/kpi.md`: `Indicator` = Sales, `TrendLine` = `Date[Year]` (numeric, 2011 to 2013, so no year filter on this one; the indicator shows the last point, 2013), `Goal` = Sales Prior Year. Colours: good `#0f7a5c`, bad `#d94f30`, neutral `#75758a`; trend line `#4c6ee6`. Height 104. Say what the value, the goal text and the colours are expected to be.
- `spike-g`: same as `spike-f` but `TrendLine` = `Date[Month Start]` and a visual filter `Date[Year]` = 2013 (12 points). Note that the indicator then shows the last month, not the year; say so.

Sources: the card guides (`references/authoring/card.md`, `card-part-02.md`, `card-part-03.md`), `kpi.md`, Data Goblin `modifying-theme-json/examples/visualTypes/kpi.md` and `pbi-report-design/references/cards-and-kpis.md`. Use the tool lookups: `powerbi-report-author formatting list-objects kpi`, `formatting describe-object cardVisual referenceLabelValue`. Fields come from `fabric/sm_dwh_sales.SemanticModel/definition/`.

Validate each variant: `powerbi-report-author validate docs/report-build/card_spike2/rpt_card_spike2.Report`. Prefer forms that pass. If a form is rejected, note the exact code.

## Output (write `docs/report-build/card_spike2/NOTES.md`)

For each variant: what it tries, the validator result, the source rule it follows, and what you expect to see when rendered. Your best guess for the form to use on all four KPI cards, and why. Anything you could not find.
