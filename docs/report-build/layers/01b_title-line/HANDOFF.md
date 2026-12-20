p1-title-bar: x 0, y 0, w 1280, h 52; white #ffffff rectangle, opaque, no outline, z 0, tabOrder -1.
p1-title-bar-line: x 0, y 51, w 1280, h 1; fill explicitly shown, opaque #d9d9dd rectangle, outline shown in #d9d9dd at 1 px, zero padding, z 1, tabOrder -1, alt text "Title bar divider".
Gaps: divider overlaps the title bar's bottom 1 px; both span the full canvas width. No adjacent visual gaps apply to these layered shapes.
Validator last line: succeededWithWarnings; errorCount 0; warningCount 1 (existing p1-title textbox height may clip).
Review: The outline is explicitly colored to address the dark rendered divider. The cause and the new rendered color remain unconfirmed until the published report is checked independently. The course uses fixed 1280 px coordinates and a decorative 1 px shape; real projects should verify rendering, accessibility, and title clipping in the target host.
