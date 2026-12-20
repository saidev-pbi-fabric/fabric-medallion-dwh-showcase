# Plan: visual template catalog (Saidev yes 2026-12-15, "Yes, run pilot")

Start with a catalog that links to Kurt Buhler's files without copying them. The license is non-commercial (see `reference/parked_template_package.md`). Models: Luna lists, Terra reads pictures, 6.2 Sol packages. Pilot first on 3 templates to forecast time and Codex tokens.

## Step 1: License check of Kurt's skills
Done when:
- The license of the power-bi-agentic-development plugin (or its repo) is read and its allowed and forbidden uses are written in the parked note.

## Step 2: Pilot, list 3 templates (Luna)
Done when:
- 3 templates (bar-chart, line-chart, kpi-sparkline-trend) each have a row: name, family, folder path, picture link (raw GitHub URL that opens).
- Seconds and Codex tokens for the step are recorded.

## Step 3: Pilot, use lines (Terra)
Done when:
- Each of the 3 rows has a one-line use and a "not when" line written from its picture.
- Claude checks all 3 against their pictures and they match; seconds and tokens are recorded.

## Step 4: Forecast
Done when:
- A forecast for 57 templates (time and tokens) is written with the formula and the measured numbers, and shown to Saidev.

## Results (pilot, 2026-12-15)
- Step 1 DONE: Kurt's skills repo (data-goblin/power-bi-agentic-development) is GPL-3.0 [live, GitHub license API and LICENSE text]. The template toolbox is a different, non-commercial custom license. Not legal advice.
- Step 2 DONE: 3 rows, 3 of 3 picture links return HTTP 200. Luna 6 s, 5,394 tokens. The row list itself needs no model: a script built it from the file list.
- Step 3 DONE: Terra 8 s (includes downloading 3 pictures), 2,517 tokens. Claude read all 3 pictures: bar, line and KPI sparkline use lines match.
- Step 4 forecast for 57 templates (estimate, pilot is small; per-run overhead is unknown): Terra picture step about 57 x 3 s = 3 min of model time, in 5 to 6 runs of about 10 pictures, plus overhead: 5 to 10 min and roughly 50,000 to 80,000 Codex tokens. Packaging by Sol: 5 to 10 min (untested). Claude checks and one fix round: 15 to 30 min. Total about 30 to 60 min.
