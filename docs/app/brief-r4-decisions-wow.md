# Codex brief: round 4, Decisions layer that adds value, a "wow" feel, and the persona fixes

Real project practice: build and review as a real project would. Where this simplifies a real project (browser storage instead of a Fabric database, no real sign-in), say so in the handoff.
Touch only: apps/bundle-explorer/ (src, index.html, check-round2.mjs, README; NOT data/snapshot.json), docs/proofs/bundle-explorer/ (new round4 files, README), docs/app/ (notes). No Fabric, no sign-in, no push, no commit.

## Part 0: persona fixes first
Read docs/app/persona-review-r3.md (the first-time reviewer's ranked problems). Fix every item marked high and the top 5 list. List each fix and each item you skipped, with the reason, in docs/app/r4-fixes.md.

## Part 1: Decisions layer (must add real value, not a label)
Purpose: turn an insight into a tracked decision with the evidence attached, so a team can review it later and nobody argues about which numbers were on screen.
1. "Viewing as" selector in the header: Category Manager, Sales Lead, Analyst (names are fictional). Rights: Category Manager proposes; Sales Lead approves or rejects (a reason is required); Analyst reads and comments. A role without the right sees the button disabled with a one-line reason.
2. "Pin as proposal" button in the Buyer returns panel. Pinning freezes the evidence at that moment: bike, add-on, year, country, window days, share of bike orders, paired orders, first-time buyers, eligible buyers, came back, return rate. The user adds a one-line action ("Test a helmet offer on Mountain bikes") and an expected result. Short, validated, max 160 characters.
3. Decisions drawer (slide-over, opened by a "Decisions (n)" button with a count badge): three columns Proposed, Approved, Rejected. Cards show the frozen evidence in a compact row, the action, who, role and when. Buttons: Approve, Reject (reason), Comment, "Reopen in explorer" (restores year, country, window and the pair so the reader sees the same picture again).
4. History: every pin, comment, approval and rejection is an append-only record: {kind, payload, id, country, by, at, role} (same shape as the Country Control File app). The drawer has a History tab with the full timeline.
5. Share out: "Copy summary" (plain text for an email: decision, evidence line, status, who, when) and "Download CSV" of all decisions.
6. Storage: a small `DecisionStore` interface in src/decisions.ts (list, add) with a browser localStorage implementation. No network code. The interface is the seam where a Fabric database implementation goes later. A "Reset demo data" link clears it. Persistence must survive a page reload. Never store anything except the records above.
7. Seed: none. First open shows an empty drawer with one sentence on what it is for.
8. Unit tests first (vitest), file src/decisions.test.ts: role rules (who may pin, approve, reject), reject needs a reason, comment length limit, evidence freeze equals summarize() for the pair and window at pin time, history is append-only and ordered, reopen restores state, CSV and summary text contain the evidence numbers.

## Part 2: "wow" feel (colour and motion), within the design system
The screen is polished but feels flat. Raise the feel without clutter:
1. Theme toggle Light and Night (header, remembered in memory only). Light stays Cohere light (signature-design-system). Night is the optional dark theme from the same skill: deep ink background, ribbons that glow softly, orange kept as the "came back" colour. Contrast stays at least 4.5:1 for text in both themes.
2. Ribbon flow: a slow stream of small dots moving along each ribbon (stroke-dashoffset or d3 timer), speed tied to order count, paused on hover of another ribbon, off when reduced motion is on, and paused when the tab is hidden. Keep CPU low (cap at 30 fps, under 5 percent CPU idle in the check).
3. Load sequence: header settles, KPI numbers roll up, nodes grow, ribbons draw in, ring sweeps with a small end dot. Total under 1.2 s. Select a ribbon: it lifts with a soft glow, others dim; the right panel crossfades.
4. Pin moment: the pin button flies a small card to the Decisions count badge (FLIP), the badge bumps once; a status change slides the card to its new column.
5. All of it interruptible, no layout animation of large areas, transform and opacity and SVG path only. Reduced motion: no dots, no flights, no glow animation, instant state.

## Done when
- Test count before: `npm test` 22 passed. Test count after: at least 34 passed (22 plus at least 12 new), 0 failed.
- `npm run build` passes; mockup.html rebuilt.
- Edge check (extend check-round2.mjs, Playwright msedge, local pages only, stop any server you start, 1366 px, app and mockup, reduced motion on and off): as Category Manager pin a proposal; reload and see it still there; switch to Sales Lead and approve one and reject one with a reason; switch to Analyst and see disabled buttons with reasons; "Reopen in explorer" restores the pair and window; Copy summary text contains the evidence numbers; CSV download has one row per decision; theme toggle works and h1 stays at most 20px; no console errors; no page-level horizontal scroll; idle CPU check for the ribbon dots (report the number).
- Screenshots in docs/proofs/bundle-explorer/: round4-light-default.png, round4-night-default.png, round4-pin-form.png, round4-drawer-columns.png, round4-history.png, round4-analyst-disabled.png, round4-mid-flight.png. Add a short round4 section to the proofs README.
- stdout ends with test count after, build result, Edge result lines, screenshot list, what you did not do. Do not stop before the Edge check and screenshots are done.

Skill list (use or skip, with reason):
- USE `impeccable`, `emil-design-eng`, `animation-vocabulary`, `signature-design-system` (light and dark tokens), `dataviz` if available (say if not).
- USE agent-skills `frontend-ui-engineering`, `test-driven-development`, `incremental-implementation`, `security-and-hardening` (validate and escape all user text, no HTML injection).
- SKIP `ui-ux-pro-max` (impeccable covers it); SKIP all Fabric, Power BI, Jira, email and LinkedIn skills.
Rules: never run bare python or node; use npm scripts and script files. No em or en dashes in any file. No absolute paths, IDs or real customer names in files or in stored records. Browser: Playwright msedge only, limited to the page checks above.
Click check: pin a proposal, approve and reject as Sales Lead, switch to Analyst, reopen in explorer, toggle theme, change the window, with reduced motion on and off.

## Addendum: decisions on the persona review (owner is not available; Claude decided)
- Fix all items 1, 2, 3, 4, 6, 8 as Terra wrote them (items 1, 2 and 6 are wording and labels; item 3 first render; item 4 label the Full history block with its cutoff and contrast it with the window figure; item 8 add the denominator line under the grid).
- Item 3 detail: on first load show a quiet skeleton, then the settled numbers fade in. No intermediate counts on first load. The roll-up count animation stays only after a user change (Year, Country, window).
- Item 5 (Grid first): do NOT switch the default tab. Flow stays the default because it is the differentiator. Instead add a ranked "Top add-ons for this bike" strip (top 3 with share and orders) under the Flow legend, so a reader gets the answer without tracing ribbons.
- Item 7 (export) is covered by Part 1 "Share out".
- Add these to docs/app/r4-fixes.md with status.
Test count: the Part 0 label fixes need at least 2 extra assertions (the heading text and the skeleton state), so test count after is at least 36 passed.
