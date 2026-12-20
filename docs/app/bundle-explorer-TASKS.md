# Bundle and Return Explorer build plan

Use one app for both outputs. Stacked bars keep zero returns legible when a Sankey link would disappear. Give the 90-day comparison its own denominator. The grid and flow can be built independently after the data checks.

- [x] 1. Set up the local toolchain and write Vitest checks in src/data.test.ts.
  Done when npm test fails on the missing calculation and covers all five 2013 checks in the spec.
- [x] 2. Aggregate the snapshot in src/data.ts after task 1.
  Done when npm test passes for All, individual countries, zero orders and the two cohort definitions.
- [x] 3. Build the header, totals and D3 grid in index.html and src after task 2.
  Done when the default cell shows 41.1%, keyboard selection works and filters update totals and shares.
- [x] 4. Draw the return bars and comparison after task 2.
  Done when the demo shows 304 first buyers, zero returns and the separate 11.0% comparison. Check Australia and a year with no pairs.
- [x] 5. Package the offline mockup and document the app after tasks 3 and 4.
  Done when npm run build succeeds, README covers setup and limits, and mockup.html opens without network requests or console errors.
- [x] 6. Check both surfaces in Edge after task 5.
  Done when clicks work with reduced motion on and off, focus stays visible, the page fits 1366 px and the final test and build pass.

Review the data at task 2, the demo at task 4 and both outputs at task 6. Keep independent review and publication outside this build.

