# B8 Summary handoff

Status: incomplete. The Summary report files have been rebuilt, but validation and rendered review remain open.

- Theme: reused the registered Mockup v2 theme installed in the prior run. The page is 1120 by 630.
- Heading: one textbox with a static finding and a dynamic text-run expression bound to Sales[Summary Subtitle]. Its rendering and filter response are unverified.
- Navigation: two action buttons occupy the navigator box. The Growth button targets page id `growth`, which is not present yet.
- Slicers: two 36 px dropdowns with separate labels. Cross-page synchronization remains to be implemented and tested with Growth.
- Cards: four native cards use the existing reference-label selectors, 2013 visual filters and corresponding YoY measures. Four separate area visuals overlay the cards; each has a 2013 filter and accent color.
- Charts: a native line chart binds month, year and sales; the native 100% stacked column binds year, basket type and orders. Basket labels are all hidden because selective suppression for single-segment bars has not been established. The title, formatting, chronological order, color selectors and chart behavior need a rendered review.
- The obsolete visual JSON files were removed. Their 25 now-empty folders remain: the sandbox refused removal with an access-rights error. The validator reports each folder as an error. No attempt was made to bypass that restriction.
- The approved slicer exception entries reference the old `p1-year-slicer` and `p1-country-slicer` paths, while the contract requires `summary-year` and `summary-country`; therefore their applicability to these new paths is not established. No exceptions were changed.
- Validator final line: `{"data":{"result":"failed","errorCount":27,"warningCount":2,"outFile":"<local path>"}}`. The errors comprise 25 empty folders and two slicer height findings; two label-height warnings remain.
- The layer check, publish, screenshot, live values and interactions were not run. The validator cannot establish visual fidelity or measure results. A real project needs the rendered and data checks before sign-off; the course sample simplifies the fixed 2013 comparison and fictional reference values.
