# R10 handoff

- Windows: the picker offers 90 and 180 days and defaults to 180. A saved 60-day decision opens and can be restored. The underlying summaries still support older windows.
- Evidence: comparison rings have matching sizes. Counts appear in the full-width evidence row, with a small-group label beside the eligible count and a visible caution. Help starts closed. Full-history measures remain available. The drawer has a visible title, takes focus, closes on Escape, and returns focus to its opening button.
- Ribbons: visual widths have a three-unit minimum; larger widths remain proportional and labels retain order counts.
- Tests: before, 123 passed in 15 files. After, 127 passed in 15 files. `npm run typecheck`, `npm run build`, `npm run lint`, and `npm run test` passed. The build warns that a minified chunk exceeds 500 kB. Its existing prebuild command writes `.env.local`.
- Edge headless with an in-memory store: at 1366 px, Flow column bottoms were 781 and 781 px; Grid bottoms were 655 and 655 px. At 1024 px, the columns stack: Flow bottoms were 911 and 1360 px, Grid bottoms were 695 and 1143 px. Page scroll width equaled viewport width at both sizes. The check also exercised the old decision, comparison, disclosure, and drawer keyboard behavior.
- The named test-driven-development skill was not found in the usual local skill locations. Failing checks were written and run before implementation instead. The browser check uses the existing local Playwright installation.
- No packages were installed, and no sign-in, deployment, push, or commit was performed.

## r11 card wording

- Cards show evidence on three lines, including all counts, the cutoff date, and a caution for groups with fewer than 100 eligible buyers. Authors use a short sign-in name, a self-selected demo role, and a date and time. History uses the same author format.
- Saved fields and CSV columns are unchanged. A test covers a saved 60-day row, small-group caution, and proposal, comment, and approval authors.
- Tests: before, 127 passed in 15 files. After, 128 passed in 15 files. `npm run typecheck`, `npm run build`, `npm run lint`, and `npm run test` passed. The build retains the existing large-chunk warning and writes `.env.local` in prebuild.
- The existing in-memory Edge check passed at 1366 and 1024 px, including the old row and page overflow checks. The card was not visually inspected.
- The named test-driven-development skill was not found in the usual local skill locations. The new test was run and failed before implementation.

## r13 fix

- Reopening a saved 30- or 60-day decision keeps the first radio in the Tab order and shows its saved window. Selecting a listed window hides the note. The history label now says returns are counted by the data cutoff.
- Tests: before, 128 passed in 15 files. After, 129 passed in 15 files. The new regression test and Edge check failed on the missing Tab stop before the fix. `npm run typecheck`, `npm run build`, `npm run lint`, and `npm run test` passed. The existing build warning for a chunk over 500 kB remains; prebuild writes `.env.local`.
- The Edge layout check passed at 1366 and 1024 px, including reopening the 60-day decision and selecting 180 days. No page-level horizontal overflow was detected.
- The named test-driven-development skill was not found in the available local skill directories; failing checks were written and run first. No packages were installed, and no sign-in, deployment, push, or commit was performed.

## r14 gap

- The gauge area takes the available panel height, rings grow to 190 px within their columns, and the caution follows the pin button. Copy, help behavior, and reduced motion are unchanged.
- The Edge check first failed with 188 px between button and caution. Afterward, all eight combinations of Flow or Grid, comparison on or off, and 90 or 180 days measured 22 px from button to caution and 20 px from caution to panel bottom at 1366 px. Rings stayed within their columns at 1024 and 390 px, and the existing layout check passed without page overflow.
- Tests: before, 129 passed in 15 files; after, 129 passed in 15 files. `npm run test`, `npm run typecheck`, `npm run build`, and `npm run lint` passed. The build retains the existing large-chunk warning and prebuild writes `.env.local`.
- The named test-driven-development skill was unavailable; the Edge regression check was run and failed before the CSS change. No packages were installed, and no sign-in, deployment, push, or commit was performed.
