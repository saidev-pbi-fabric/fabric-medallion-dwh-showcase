# Agreed default output format (shown to the owner 2026-12-15; owner reviews after the build)

```
<Report name>: design review (<evidence used: metadata / screenshots / requirements>)
Stage: <pre-development | development | pre-deployment>
Overall: <one or two sentences>. <n> critical, <n> major, <n> minor.

CRITICAL  C. Colour  | Summary > Sales trend line (visual id 1a2b3c)
  Issue: red and green are the only signal for loss and gain.
  Evidence: screenshot summary.png; theme colours in StaticResources/... line 12.
  Why: about 1 in 12 men cannot tell them apart.
  Fix: add a +/- sign or an arrow. Source: R27, pbi-report-design/references/visual-colors.md:40

MAJOR     A. Visual choice | Growth > Region pie (visual id 4d5e6f)
  Issue: 9 slices, with 6 under 5%.
  Evidence: pages/growth/visuals/4d5e6f/visual.json (pieChart, 9 categories from TMDL)
  Fix: a sorted bar chart.

MINOR     D. Story | Summary > page title
  Issue: the title is "Summary".
  Fix: state the finding, for example "Sales up 12%".

Needs a look: slicer order on Growth (metadata only)
Ask the business: is 2012 the right comparison year?
Next actions: 1. ... 2. ... 3. ...
```
Short lines per finding. Plain words for the reader, file paths and ids for the developer.
