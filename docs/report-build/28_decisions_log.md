# Decisions log for Saidev (page 1 build, 2026-12-12)

Claude decided these while Saidev was away or when he delegated ("be the decision maker"). Saidev reviews this list. Each line says who decided and why.

| # | Decision | Who | Why |
|---|---|---|---|
| 1 | Build page 1 in 3 builds, then polish rounds, not 8 layers | Saidev (chat) | Layers were too slow and used too many tokens |
| 2 | Two 36 px filters keep the Microsoft validator error `PBIR_SLICER_HEIGHT_BELOW_FLOOR`, listed in `layers/validator_exceptions.json` | Saidev (chat: "option 1") | They render cleanly at 36 px; the HTML and the spec say 36 px |
| 3 | Park the card change value and trend line during builds 1 to 3, then test two routes (new card with a proven selector form, older `kpi` visual) | Claude | Two fix rounds failed; the earlier Fiber Daily reports show the working forms |
| 4 | Chart colours: Bike only blue `#4c6ee6`, Bike + add-on `#d94f30`, Add-on only `#17171c` | Claude, from the HTML picture | The first brief had them wrong (a guess) |
| 5 | Matrix gradient starts at `#f1f5ff` (HTML token), not `#e8edff` | Claude, from the colour audit | HTML uses `#f1f5ff` |
| 6 | "What changed" text box is too big: replace it with a full-width bottom strip of 4 short text columns; matrix and chart height 544 to 400 | Saidev (chat: "can't be that huge"), layout chosen by Claude | The 398 x 544 box is mostly empty; the HTML has the same fault. The report will differ from the HTML here by design |
| 7 | Small labels "Year" and "Country" above the filters, the "orders" line in each matrix cell, matrix tooltips: parked | Claude | Not needed for about 80% match; the matrix has no tooltip role in the installed tool |

Rules that stayed fixed: no push, no deletes, no weakened checks (only Saidev approves a validator exception).

## Later decisions (2026-12-12)

- **8. Fonts in the HTML:** only Power BI fonts (Segoe UI with weights 400, 600, 700). Saidev's request.
- **9. HTML is the gold standard:** pixel canvas, pt fonts, 4 px grid, data attributes, contract check, spec export. Default page 1120 x 630 (16:9), to be confirmed by Saidev in Edge.
- **10. A portable standard for any job or client: "B-lite".** Decided by Claude on Saidev's delegation ("decide and do it for me"), after two independent reviews (a Codex design review and a cold consultant agent) that agreed. B-lite = one mock-up spec, the contract check script, the recipes folder from the fictional sample model, a starter HTML with checklists, a version pin and a plain-files fallback. DEFERRED until a second engagement proves the need: `doctor`, `new-engagement`, the core/adapter split, the Claude skill, a public repo. The playbook stays local and unpushed. **Push scope (Saidev, 2026-12-12, his words: "we only need to understand the process, convert them into ... reusable skill or instructions ... only these things need to be pushed"):** only the process, the skeleton and reusable instructions may be pushed. Never client data, client reports, client numbers, or screenshots of client reports. Saidev decided that no agreement check is needed for this scope; Claude raised the ownership risk once and does not repeat it. Saidev reviews this decision.
- **11. Quarterly smoke build** of the sample report, with the date in the repo, so the standard does not rot. Retire any recipe not used in 12 months.
- **12. Report is 2 pages, not 4 (Saidev, 2026-12-13):** "if it is 2, it is amazing". Page 1 Summary, page 2 Growth (option B: 4 cards, one waterfall by country, top movers). HTML is static (the build blueprint). Callout column dropped: a live subtitle line (model measure) and finding-style titles replace it. Both pages carry the same Year and Country filters. Details: `docs/report-build/34_two_page_plan.md`.
- **13. Colour palette H4 locked (Saidev, 2026-12-13):** cool slate greys and one ocean blue. Highlight `#1d5fa8`, context `#8a94a6` and `#4b5565`, tint `#eef3fa`, muted text `#595959`, status up `#1f7a4d`, bad `#b83220` (small change text only, with arrow and sign). Header is white with a 3 px blue line. All marks 3 to 1 or better and all text 4.5 to 1 or better on white (script `26_palette_contrast_readonly.py`). Earlier rounds rejected: Cohere orange-red (dark header, dark blocks), slate B, bright blue `#4c6ee6`. Why: Power BI needs a conventional, calm business look; Cohere stays in the HTML docs, not the report. `docs/mockups/tokens.json` updated; the theme file made from the old tokens must be regenerated.

- **14. Grid gap (2026-12-13):** use 16 px gaps instead of 12 px. Four 260 px columns and three gaps fit the 1088 px content width exactly.
- **15. Design v2 approved (Saidev, 2026-12-13):** "approved, it looks solid, no point in wasting time on smaller things, finish it entirely". Both pages as in commit 942bfde. Model measures approved to build in the same message. Filter-state numbers are checked later by querying the live model, not from the HTML.
