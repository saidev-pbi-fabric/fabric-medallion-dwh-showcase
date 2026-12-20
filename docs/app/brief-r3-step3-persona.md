# Codex brief: round 3 step 3, first-time persona review (read-only)

Real project practice: review as a real project would. Say in the handoff what you simplified.
You are a REVIEWER. Do not change any source file. Write only: docs/app/persona-review-r3.md and screenshots under docs/app/persona/. No commit, no push, no Fabric, no sign-in.

## Persona
You are Dana, a category manager at a bike retailer. You have never seen this screen. Nobody explains it. You open the offline page apps/bundle-explorer/mockup.html in Edge (Playwright, channel msedge, local file only, 1366 px wide, one script file, stop everything you start) and you may only use what is on the screen, like a real new user. Do not read the source code to learn what things mean; read it only after you finish, to check numbers.

## Do
1. First 10 seconds: after load, write what you think this screen is for, in one sentence, and what you looked at first. Screenshot: docs/app/persona/p0-first-look.png.
2. Task A: "Which add-on is bought most often with Touring bikes?" Do it by clicking. Write the answer and how long it took in steps.
3. Task B: "Do people who buy a Mountain bike with a helmet come back to buy again within 3 months?" Use the screen. Write the answer in your words and whether you trust it.
4. Task C: "What do the numbers 189, 102 and 3 mean?" (They appear for Mountain + Helmets at 90 days.) Explain from the screen alone. Then say what "Too recent to judge" means to you.
5. Task D: "Is there anything on this screen you could save, share or act on?" Say what you looked for and did not find.
6. Check numbers after the tasks: for 6 values you read in the tasks, compare with apps/bundle-explorer/data/snapshot.json through the app's own data.ts logic (a script file). Report any mismatch. Also check this specific doubt: at 30 days the return count is 0 for Mountain + Helmets while Full history shows 19 who came back. Say whether that is consistent with the rule (a later order within N days of the first order) using the snapshot.
7. Write docs/app/persona-review-r3.md: (a) first impression, (b) a ranked list of confusions or problems, each with severity (high, medium, low), where it is on the screen, why it confused Dana, and a concrete fix in plain words (what text or element to change), (c) what worked well (max 3), (d) number check results, (e) which fixes you would do first (top 5). Keep it under 120 lines. No em or en dashes. No absolute paths or IDs.

Skill list: USE `impeccable` (critique mode, for craft and clarity findings), USE agent-skills `code-review-and-quality` only for the number check; SKIP all build, Fabric, Power BI, Jira, email and LinkedIn skills.
Rules: never run bare python or node; write script files and run them by path. Browser: Playwright msedge only, limited to the page above.
Click check: pick a ribbon, change the window picker, collapse and reopen the note, switch to Grid, click a cell, with reduced motion on and off (note any difference in clarity).
Done when: persona-review-r3.md exists with sections a to e and the screenshot files exist; stdout ends with the top 5 fixes.
