# Round 2 feedback for arm A (one fix round only)

Checked on the published dev report (Edge, 1366 px) and against the model. Fix these, then re-run your validators and update `build/HANDOFF.md` (add a "Round 2" section with elapsed time):

1. The "Summary" navigator button renders as a tiny clipped box (the page shows a squeezed "S"). The three buttons must all be readable and sit inside the spec box for `p1-page-navigator`.
2. The four cards show "vs 2012 -- --" or "2012 --" instead of the change against 2012 (spec: for example "+179.8% vs 2012" on the Sales card). Show the prior year comparison with a real value wherever the model has a measure for it.
3. The matrix has no Total column. The spec matrix shows month rows, year columns and a Total column. Add it.

Do not change anything else. Same rules as `docs/report-build/11_page1_brief.md`.
