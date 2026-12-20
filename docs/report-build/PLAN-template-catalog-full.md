# Plan: full visual template catalog (Saidev yes 2026-12-15, "Yes, run it")

The catalog links to Kurt Buhler's template files without copying them. Source list: the toolbox file tree saved on 2026-12-15. Pilot proved the method (`PLAN-template-catalog.md`).

## Step 1: Build the rows by script
Done when:
- One row per template folder that has a picture, in bar-charts, kpi-cards and line-charts: name, family, folder, picture link, link to the template folder. Overview pictures are marked "overview".
- Every picture link returns HTTP 200 (count quoted).

## Step 2: Use lines (Terra, batches of about 10 pictures at the same time)
Done when:
- Every row has a one-line Use, a Not when line and a Looks like line.
- Row count in equals row count out, per batch.

## Step 3: Package (6.2 Sol)
Done when:
- `powerbi-template-catalog` skill exists globally with a catalog file of all rows, grouped by family, a short routing section ("which template for which question"), the license note (toolbox is non-commercial, links only), and how to use a template as a base for our own version.
- Validator shows 0 errors.

## Step 4: Check
Done when:
- Claude compares 6 random rows against their pictures and all 6 match.
- The router skill lists the new skill.
- Time and Codex tokens per step are recorded next to the pilot forecast.

## Results (run 2026-12-15)
- Step 1 DONE: 58 rows (21 bar, 21 KPI, 16 line; 6 overview pictures), 58 of 58 picture links return 200. 2 seconds, no model (script).
- Step 2 DONE: 6 parallel Terra runs, 58 of 58 rows have use lines (rows in = rows out in every batch). 16 seconds wall time, 40,809 Codex tokens in total.
- Step 3 DONE: skill `powerbi-template-catalog` (58 rows, 58 links). Sol: 178 seconds, 47,028 tokens. Validator: 0 errors, 1 warning, 1 note. The warning is the words "last year" in 3 use lines (they describe a visual that compares with last year, not a stale tool fact). The note is a link between two reference files. Both accepted.
- Step 4 DONE: Claude read 6 random pictures (bar-chart, rounded-bar-chart, boolean-conditional-text, kpi-trend-comparison, error-bands, stacked-area): all 6 use lines match. The router skill now lists the new skill (validator 0 errors, 57 names resolve).
- Forecast check: the pilot forecast of 30 to 60 minutes was too high for the model steps. Measured: about 3.3 minutes of model time and about 88,000 Codex tokens for steps 2 and 3 together (forecast was 50,000 to 80,000). My own checks took the rest.
