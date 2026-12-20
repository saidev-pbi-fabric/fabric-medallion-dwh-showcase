# B9 Growth handoff

Status: authored, pending rendered review. This fix round changed only the movers chart and products card in the report.

1. The Growth page and page order remain as previously built: 1120 by 630, after Summary, with Summary active.
2. The header, navigation, slicers and subtitle remain as previously built. Slicers are not synced because the Summary slicer files are outside the allowed paths. The 2013 visual filters intersect with the Year slicer.
3. The products card still uses Products Declined and Products Compared. Its reference value now has a custom format intended to display `of 80 products compared`, with the reference title hidden. Power BI rendering must confirm that the custom format is honored and the line fits; the exact wording is not yet verified.
4. The waterfall remains the native country-change waterfall with a single total. It does not show separate 2012 opening and 2013 closing totals. Its existing subtitle describes the available form.
5. The movers chart now binds Top Mover Change, retains the 2013 filter, sorts descending, and has conditional colors for positive and negative values. Its title, subtitle, 8 pt outside-end labels, hidden value axis and hidden gridlines are configured. The measure's format is signed currency and the labels use thousands. The measure selects up to three gainers and three decliners; confirm the six bars, colors, labels and absence of a scrollbar in the rendered report.

The attempt to rerun all 16 recorded lookups encountered intermittent sandbox process access errors; the existing lookup files remain in place. The validator found four 36 px slicer errors, four textbox height warnings and seven duplicate filter-name warnings. No exception was added. Edge capture and independent visual review remain with Claude. The layer check and publication were not run; no commit was made.

The course uses a fixed 2012 to 2013 comparison. For a real project, agree on year-selection behavior and test ranking, ties, filters, signed formatting, accessibility and the waterfall totals against the live model before release.

Validator last line (`--format text`): `4 error(s), 11 warning(s); result=failed`
