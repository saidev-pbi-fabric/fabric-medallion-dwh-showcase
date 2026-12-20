# Round 2 feedback for arm C (one fix round only)

Checked on the published dev report (Edge, 1366 px) and against the model. Fix these, then re-run your validators and update `build/HANDOFF.md` (add a "Round 2" section with elapsed time):

1. The four cards show shortened numbers ("16M", "21K", "17K") and the text is clipped. The spec shows full numbers, for example 16,344,878 and 21,287, fully visible inside the card.
2. The matrix is cut off on the right: the Total column is clipped and a horizontal scrollbar shows. All columns must fit inside the box.
3. The `p1-page-navigator` group is up to 188 px away from its spec box. Move it into the spec box.
4. The Year and Country slicers show only their label and no dropdown. They must look like dropdowns, as in the mock-up.

Do not change anything else. Same rules as `docs/report-build/11_page1_brief.md`.
