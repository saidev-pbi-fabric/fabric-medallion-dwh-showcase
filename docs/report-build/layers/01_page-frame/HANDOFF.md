# Layer 1 handoff

Status: incomplete. The report files were built and validated, but the process check did not reach a verdict and rendered review has not been completed.

- p1-title-bar: x 0, y 0, width 1280, height 52; rectangle, no font.
- p1-title: x 16, y 6, width 600, height 24; Segoe UI Semibold, 19 px, #17171c.
- p1-subtitle: x 16, y 31, width 613, height 24; Segoe UI, 12 px, #75758a.

The canvas is 1280 by 720 with a #eeece7 background. The registered custom theme contains the specified palette and Segoe UI text classes. The title boxes have zero padding, no background or border, alt text, and tab order -1.

The shape outline runs around all four edges, rather than only the bottom. Power BI's shape outline does not provide a bottom-only setting and the brief excludes a second shape. The validator warns that the title box may be too short. Text fit, line wrapping, alignment, colour, and overlap remain unverified without a rendered screenshot. The title and subtitle boxes overlap vertically by 5 px; the impact on rendering is unknown. The subtitle uses Q1 and KPI as specified; the design guide recommends spelling out abbreviations. A real project should check those terms with its readers and verify accessibility and rendering in the actual report, rather than treating the course mock-up as proof of usability.

Validator last line: {"data":{"result":"succeededWithWarnings","errorCount":0,"warningCount":1, ... "PBIR_TEXTBOX_HEIGHT_BELOW_FLOOR" ...}}. The warning identifies the title box and recommends a minimum height of 30 px.

Check last line: PermissionError: [WinError 5] Access is denied, during cleanup of the Python temporary directory. No LAYER verdict was printed. Both the default temporary location and a workspace temporary location failed. The failed temporary directory in the workspace could not be removed because access was denied.

Fix rounds used: 1. The second check invocation was a retry using a workspace temporary location. The required PASS, independent rule review, publish, and 1366 px screenshot comparison remain outstanding. No report files were written after validation and hashes were recorded. No commit was made.