# Round 2 feedback for arm F (one fix round only)

Checked on the published dev report (Edge, 1366 px) and against the model. Fix these, then re-run your own checks and update `build/HANDOFF.md` (add a "Round 2" section with elapsed time):

1. The four cards show shortened numbers ("16M", "21K", "17K") and the text is clipped. The spec shows full numbers, for example 16,344,878 and 21,287, fully visible inside the card.
2. The three navigator buttons show no text. Each must show its label (Summary, Growth, Customers).
3. The Year and Country slicers show only their label and no dropdown. They must look like dropdowns, as in the mock-up.
4. The matrix has no visible Total column fit problem to fix, but the Total column header and values must be fully visible inside the box.

Do not change anything else. Same rules as `docs/report-build/11_page1_brief.md`.
