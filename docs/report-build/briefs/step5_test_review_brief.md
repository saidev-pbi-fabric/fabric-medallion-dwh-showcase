# Codex brief: Step 5, run the design-review skill on Sales Review (read-only, one output file)

Real project practice: review as a real project would. Never run bare `python` or interactive programs. Write ONLY the output file below.

1. Read and follow the skill: `~/.claude/skills/powerbi-design-review/SKILL.md` and load its reference files when it says so. Resolve Kurt's files and the rules file as the skill describes.
2. Stage: pre-deployment (the report is published in a dev workspace).
3. Evidence:
   - PBIR report files: `fabric/rpt_sales_review.Report/definition/` (pages `summary` = "Summary", `growth` = "Growth").
   - Semantic model TMDL: `fabric/sm_dwh_sales.SemanticModel/definition/` (only when relevant).
   - Screenshots, attached to this run: image 1 = Summary page, image 2 = Growth page (1175 x 700 window, signed-in Edge, default filter state, taken 2026-12-15). Name them `summary.png` and `growth.png` in evidence.
   - Requirements and audience: `docs/report-build/30_build5_brief.md` and `PLAN.md` if they state audience; otherwise put audience under "Ask the business".
4. Output: write `docs/report-build/reviews/sales_review_design_review_2026-12-15.md` in the skill's output format. Every finding names the page, the visual id (folder name under `visuals/`) and the file path. Mark each finding's evidence type. Keep metadata-only items under "Needs a look".
5. At the end add a section "Test notes" with: which skill files you loaded, any skill instruction that was unclear or wrong (with SKILL file:line), and the count of findings per severity.
