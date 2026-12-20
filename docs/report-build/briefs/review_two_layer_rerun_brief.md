# Codex brief: rerun the design review on Sales Review with the two-layer output

Real project practice. Never run bare `python` or interactive programs. Write ONLY the two output files below. Plain words, no em dashes.

1. Read and follow `~/.claude/skills/powerbi-design-review/SKILL.md` and its references when it says so.
2. Stage: pre-deployment. Report files: `fabric/rpt_sales_review.Report/definition/` (pages summary = "Summary", growth = "Growth"). Model: `fabric/sm_dwh_sales.SemanticModel/definition/` when relevant.
3. Canvas-only screenshots (attached; also on disk for the HTML): `docs/report-build/reviews/img/summary.png` (image 1) and `docs/report-build/reviews/img/growth.png` (image 2). Use the real pixel width of each png for the box scale.
4. Questions and audience: `docs/report-build/30_build5_brief.md` and `PLAN.md`.
5. Earlier full review for reference (do not copy blindly, re-judge against the questions): `docs/report-build/reviews/sales_review_design_review_2026-12-15.md`.
6. Write:
   - `docs/report-build/reviews/sales_review_design_review.html` (layer 1, image paths relative: `img/summary.png`, `img/growth.png`)
   - `docs/report-build/reviews/sales_review_design_review_detail.md` (layer 2)
Done when: layer 1 has at most 3 fixes; every red box number matches a fix line; no file paths or ids in layer 1; layer 2 holds all findings with ids and paths.
