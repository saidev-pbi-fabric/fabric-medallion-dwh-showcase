# Lessons log: Power BI report build (read this BEFORE writing a brief)

Standing rule (Saidev, 2026-12-12): we do not figure out the same thing twice. After every build and at the end of every page, write each stumble here in the format below. Before every brief, read the "Quick rules" list and search this file for the visual type you are about to build. A lesson that repeats twice becomes a recipe, a check or a line in the brief template (the "Lives in" column).

Format of one lesson: **Symptom** (what you see) | **Wrong turn** (what we tried) | **Right way** | **Proof** (how we know) | **Lives in** (recipe, check, template or "log only").

## Quick rules (the 20 that save the most time)

1. Start every agent command with standard input closed, in the background, with a time limit.
2. The rendered report is the test. A passing validator or a passing agent report proves nothing about the picture.
3. Read exact colours, texts and numbers from the target picture into the brief. Never from memory or a guess.
4. For a new visual type, check `recipes` and the lessons first. Then spike in a scratch copy before the real report.
5. A fix that an agent calls "done" is done only after a new screenshot (and a pixel sample for colours).
6. Set fill transparency, outline and divider settings explicitly. Power BI defaults can be semi-transparent or dark.
7. Card entries need selectors. A reference label without a selector never renders.
8. A card needs about 116 px of height for value, label and change line. 88 px clips.
9. Only a person approves a validator exception. The agent never edits its own check.
10. The HTML mock-up is a guide, not a contract. If a layout wastes space, change it and log the decision.
11. Use scratch copies and git for experiments. Do not delete.
12. Windows: resolve `.cmd` tools with `shutil.which`; read git output as UTF-8; write patch files with the Write tool.
13. Mine earlier reports for a working form before spending fix rounds guessing, but copy only structure, never names (see the playbook).
14. Write the lesson in the same turn you learn it.

15. Before sending a brief, count every limit and quota in it. Two numbers that disagree stop the agent. Run `scripts/06_report/31_lint_codex_brief_readonly.py <brief>` and send only on PASS.
16. Split a build into small numbered jobs (pages, then checks, then stress view). Put "Do not stop until all parts are done" and the parts list in the brief. A large single job stops after the first pieces.
17. Never remove or change something the owner approved (sparklines, both pages visible). If a rule seems to need it, ask first.
18. Give the agent a check script that sees what a person sees (grid, stretched text, number coverage). A person-visible fault that the check cannot see will come back as feedback.
19. The agent cannot start Edge in its sandbox. Claude takes the screenshot after every job and reads it before saying done.

20. If a validator error is already covered by an approved exception, say so in the brief and say that it is not a reason to stop. Otherwise the agent stops and writes "incomplete".

21. Reproduce the owner's view before saying "fixed": his window is about 80% zoom and narrower (1175 x 700 here). A 1366 wide capture hid clipped card labels. Run `45_clip_check_readonly.js` at that size; it must print PASS.
22. Run every new check on a known-bad case first. The clip check gave a false PASS three times (zero-size container, early read, empty page) before it failed on the known-bad page.
23. Test layout variants in one scratch report (`44_make_lab_report_WRITE.py`) before touching the real report. Only the tallest card variant (136 px, padding 12, spacing 4) passed.
24. Use the built-in feature before a custom one: the slicer's own header title, and the page navigator visual. Our label boxes and buttons caused the grey edge and cost three rounds.
25. Before republishing, download the live definition (`46_download_report_readonly.py`) and diff it. The service rewrites schema versions, so compare parsed JSON, not text.
26. Validate pages against SQL in more than one filter state. It found a fixed "vs 2012" label that was wrong for 2012. Any text that depends on a filter must be a measure.

## Lessons

| # | Symptom | Wrong turn | Right way | Proof | Lives in |
|---|---|---|---|---|---|
| L01 | `codex exec` prints "Reading additional input from stdin..." and does nothing for 20 minutes | Waited on a foreground run | Start the agent with input closed (`< /dev/null` or `stdin=DEVNULL`), in the background, with a time limit | Run time dropped from 20+ min to 61 to 177 s | `17_run_layer_pipeline_WRITE.py` |
| L02 | Screenshot script says "ready" but the picture is the Power BI home page with "Unable to open Report" | Trusted "visuals found" | Check the URL holds the report id, look for error texts, fail loudly; close our own test items in the left menu when the 20-item limit is hit | Screenshot of the error; the script then opened the report | `11_capture_report_states_readonly.js` |
| L03 | 1 px divider renders dark (`#444347`) though the file says `#d9d9dd` with outline off | Changed the fill (no effect) | Set the outline explicitly: show, colour = line colour, weight 1 | Pixel sample `#dad9dd` after the fix | playbook recipe `shape-divider-1px` |
| L04 | Card change value (`vs 2012 +179.8%`) never renders, validator passes | Put the measure under `referenceLabel` with no selector; tried guessed roles `TrendLine`, `TrendVisualCategory` | Each `referenceLabel*` entry needs a selector: `data` wildcard, `metadata` = main measure query reference, `id` `field-<uuid>`, `order` | Spike 2 render showed the green value; pattern was found in an earlier Desktop-built report | playbook recipe `card-change-value` |
| L05 | A thin line draws through the card label although divider show is false | Used the measure selector for the divider | The Microsoft card guide: divider entry with selector `{id: default}`, show false | Line gone in the next render (round 2 of build 4) | recipe `card-change-value` |
| L06 | Summary button renders mid-grey (`#858585`) though fill is `#17171c` | Thought a page button pointing to its own page is drawn disabled; removed the action (still grey) | The fill had no explicit transparency and Power BI drew it semi-transparent: set fill transparency `0D` in default and disabled states | Button rendered dark after the fix | recipe (pending), brief template |
| L07 | Change line shows `3K` and `2K` instead of `3,255` and `1,787` | Left display units on auto | Set display units to None on the reference label value | Next render showed full numbers | recipe `card-change-value` |
| L08 | Card label is clipped or struck through; value, label and change line do not fit | Kept the spec's 88 px | 104 px is the minimum with a change line; 116 px holds value, label and change line | Spike renders; build 4 render | recipe `card-change-value` |
| L09 | Two 36 px dropdown slicers fail `PBIR_SLICER_HEIGHT_BELOW_FLOOR` | Fix rounds could not satisfy it | Render proves it fine: a person approved a written exception in a committed exceptions file; the check reads it. The agent tried to edit its own check and was blocked. Only a person approves | Screenshot + exceptions file + check output | process, `14_check_layer_readonly.py` |
| L10 | The "What changed" box is 398 x 544 and mostly empty | Copied the HTML size | Replace with a strip of 4 short text columns; matrix and chart get the height | Build 4 render | decision log |
| L11 | Chart colours wrong (Bike only black, HTML has blue) | Wrote colours into the brief from a guess | Read colours from the HTML picture; run `18_colour_audit_readonly.py` before writing a brief | Colour audit: 9 shared, 33 missing (all blue gradient shades), 1 wrong gradient start | `18_colour_audit_readonly.py` |
| L12 | Codex's handoff said the Summary button "already has dark disabled entries; no change made" but it rendered grey | Believed the handoff | Judge by the new screenshot | Render | Quick rule 5 |
| L13 | The older `kpi` visual shows 45,642 and a goal of -99.72% on a Year axis, and the last month on a month axis | Tried it as a sparkline route | Do not use it for annual totals | Spike 2 render | recipe note |
| L14 | The new `cardVisual` has no native trend line | Guessed role names; the validator rejected them | Use a small separate area chart beside the card with all chrome removed (Tabular Editor KPI guide; our spike) | Build 5 (pending proof) | recipe (pending) |
| L15 | Python `subprocess` cannot start `codex` or `node` on Windows | Passed bare names | Resolve with `shutil.which` | Pipeline ran | `17_run_layer_pipeline_WRITE.py` |
| L16 | Layer check failed on a rule quote with an arrow sign | Windows default code page garbled git output | Read git output as UTF-8 | Check passed | `14_check_layer_readonly.py` |
| L17 | Scrub script removed the visual type name | Default-deny treated it as free text | Known-types allowlist for `visualType` | Test T3 failed, then passed | playbook `scrub_visual.py`, test T3 |
| L18 | A delete command and a self-edit of a check were blocked by the safety system | Tried to continue the run | Do not delete in scripts; do not weaken checks; ask the person | Blocked messages | AGENTS.md rule 5 |
| L19 | One layer per visual took too long and too many tokens | Eight layers for page 1 | Build 2 to 5 groups of visuals; prove the hard pattern once; copy it | Builds: 6 to 14 visuals in 80 to 180 s of Codex time | `20_layer-build-plan.md` |
| L20 | Many fix rounds on small things | Fixed one symptom per round | Collect all gaps from one picture, fix in one round, then pixel-check | Builds 3 and 4 | Quick rule 5, process |
| L21 | Sparkline area charts render with a grey fill and a black line, not blue `#4c6ee6` (red `#d94f30` for Sales per Order), although line style and fill transparency were set | Build 5 set line style and transparency but no explicit series colour | Set the series colour explicitly (`dataPoint` fill and `lineStyles` line colour) on each sparkline | Build 5 fix round 1 render: blue line with a soft fill, red for Sales per Order | recipe `sparkline-beside-card` (to be written) |
| L22 | The sparklines drop sharply at the right end, which reads as a crash | The brief said NO year filter on the sparklines, so the date axis ran past 2013 into empty months | Put the same visual filter as the other visuals (`Date[Year]` 2011 to 2013) on every trend chart; check the right end of a trend in the render | Cold reviewer flagged the drop; build 5 render shows it | brief template (pending proof) |
| L23 | Our own page had design problems we had stopped seeing (no headline, static text boxes, meaningless colours, number-wall matrix) | Judged only against the HTML mock-up | Ask 2 independent agents with no context to review the picture and the mock-up; act on what both say | Two cold reviews agreed on 4 of 6 top problems | process (add a cold review step before sign-off) |
| L24 | Data labels stay white whatever per-series label colour we set (two build rounds changed nothing in the render) | Tried per-series label colour overrides, then a lighter series with dark labels (worse: white on light grey) | Do not fight label colours: choose series colours where the default white label is readable (blue `#4c6ee6`, dark blue `#2c3e9f`, grey `#75758a`) | Build 7 fix round 2 render | Quick rule: after one unchanged render, change the approach, not the retry |

## Numbers worth remembering (2026-12-12)

- Codex build of 6 to 14 visuals: 61 to 177 s. Input 0.35 to 1.7 million tokens, over 90% cached. After about 25 runs the Codex session limit read 10% and the weekly limit 2%.
- Publish about 22 s, screenshot about 18 s, file checks 3 to 9 s.

## How to add a lesson

Copy the last row, give it the next number, fill the five columns in the same turn you learn it. If the same lesson appears twice, promote it: a recipe in the playbook, a check in the scripts, or a line in the brief template.
| L14 | Two Codex runs stopped after about 43k tokens with only the theme file | Brief named 9 visuals and a limit of 8; Codex stopped on the conflict | Count limits before sending; raise or fix the number; split into jobs | Jobs A, B, C all finished; brief lint script 31 | quick rules 15, 16; script 31 |
| L15 | Sparklines were missing from HTML v2 | A cold review advised "no sparklines" and the brief copied it | Owner-approved items are never removed without asking | Saidev saw one page and no sparklines; fix commit e27095f | quick rule 17 |
| L16 | Charts drawn at one size and scaled to the panel: axis text looked squeezed | `preserveAspectRatio="none"` in four SVGs | viewBox equals drawn size; the check rejects "none" | render of ae7f4f1 against the next render; rule (g) in check 23 | quick rule 18 |
| L17 | Cards 264 wide next to 260; panels 540 against 536; header parts at different heights | No single grid in the brief | One grid: 4 columns of 260, margin 16, gap 16; panels span two columns | decision 14; grid rule in check 23 | decision log, check 23 |
| L18 | Page 2 hidden and no screenshots from Codex | `:not(:target)` CSS and Edge blocked in the sandbox | Show both pages; Claude takes the screenshots | both_pages_check.png | quick rule 19 |
| L19 | Build 8 stopped after the theme: handoff said "incomplete" | Validator printed the two 36 px slicer errors; the brief said "do not add exceptions" and did not mention the approved one | Brief names the approved exception file and says to continue; "your task is not done until all visuals exist" | B8 run 2 | quick rule 20 |

| L20 | Card labels cut at the top in the owner's view, fine in ours | Judged "fixed" from a 1366 px screenshot | Capture at his view (1175 x 700) and run the clip check; card height 136, container top padding 12, spacing 4 | Clip check FAIL 8 on the old layout, PASS on the new | quick rules 21, 23; scripts 43, 45 |
| L21 | Clip check printed PASS when it should fail | Read the visual container size (zero) and read too early; later an empty page passed | Use the largest child box, wait until text is stable, fail if fewer than 8 visuals | FAIL on the known-bad page; Codex review P1 acted on | quick rule 22; script 45 |
| L22 | Grey edge and tab around slicers; separate label boxes | Kept hand-made label boxes copied from the HTML sketch | Turn on the slicer header (built-in title), white outline, hide the label boxes | Saidev's manual fix in the service, then copied to both pages | quick rule 24; script 47 |
| L23 | Hand-made page buttons | Copied from the HTML sketch | Built-in `pageNavigator` visual. A layout override (orientation or padding) shrank or hid it: leave layout at default and set only text, fill and outline | Render showed both pages with the selected page marked | quick rule 24; script 47 |
| L24 | Manual edits in the service would be overwritten by a republish | Planned to publish from the repo | Download the live definition, diff the parsed JSON, copy real edits into the repo first | 44 files downloaded; diff showed his header, outline and chart width edits | quick rule 25; scripts 46, 47 |
| L25 | KPI cards said "vs 2012" with Year 2012 selected | Fixed label text in the card | Measure `Compare Label` returns vs (year - 1), bound to the label title | Page re-read in the browser: "vs 2011" | quick rule 26; model Sales table |
| L26 | Slicer script failed four times | Guessed that a click replaces the selection | The slicers are multi-select: a click toggles. Use `span.slicerText:visible`, click in order, and check the restatement text | Three states read correctly; 20 of 20 numbers matched SQL | `48_read_rendered_states_readonly.js`; parked runner brief 43 |

## Step 7 orchestration lessons (2026-12-14)

Each line: symptom, wrong turn, right way, proof.

- L27: the definition update through the Fabric MCP tool printed a 502 "ResultUnavailable" message. Wrong turn: sending it again. Right way: the update had worked, so read the definition back live. Proof: script 07.
- L28: the portal said only 15 workspaces can be open, and headless Edge could not reach the left bar to close one. Wrong turn: driving the portal. Right way: drop the portal route and use the REST API. Proof: script 05 made the connection.
- L29: a refresh step needs a Power BI connection, and the sign-in connection type needs a popup. Right way: a workspace identity connection made by REST (script 05), then bound in the definition (script 06). Proof: RefreshModel Succeeded in the good run.
- L30: Teams and Office 365 activities cannot get a connection by API. Right way: the owner adds the activity in the UI and signs in once. Then a script fills the rest from the saved definition. Proof: scripts 09 and 10.
- L31: an alert link set to Skipped only never fires when a step fails, and the UI would not draw the second link. Right way: read the saved JSON, then set Failed and Skipped by script (script 10). Proof: forced-failure run, both alerts Succeeded.
- L32: a forced failure needs no new item. Point one step at a procedure name that does not exist, run, then restore from a saved backup. Proof: script 11, restore read back live.
- L33: the shell sleep command is blocked in this tool, and a Monitor timer returned before its time. Right way: a tiny wait script (script 14) and check the clock. Proof: script 14.
- L34: the pipeline export holds a recipient address, team id and channel id. Right way: script 13 replaces them with a placeholder before the file goes in the repo.
- L35: a run with a failed step and succeeding alert steps shows run status Completed. Right way: read step results (script 08) and keep the alerts as the failure signal. Proof: run 64381a24.
- L36: Teams cannot make a group chat with only yourself, and the pipeline Group chat list may not show your own "(You)" chat. Wrong turn: hunting for a self chat or a Graph chat list (403, no Chat scope). Right way: the owner makes a small private test group chat and picks it in the editor; the saved step then shows operationType SendMessageInGroupChat with a chatId. Proof: forced failure d3b6fbf6, message arrived in the chat.
- L37: when the alert target changes, the export script must hide the new id field too (chatId). Right way: script 13 redacts to, teamId, channelId and chatId. Proof: grep of the export finds no raw id.

## Power BI skill pack lessons (2026-12-15)

- L47: the commit review graded the wrong step because the next step's goal was set in the same command as the previous commit. Right way: set each step's goal (`goal_set.py`) in its own command before work on that step. Proof: review of commit 490c7e4 graded step 2 lines.
- L48: Claude planned Claude helpers to read 29 blog posts because it assumed Codex had no web access. Wrong turn: assuming a capability. Right way: test it cheaply first (one Luna run read a post, 11k Codex tokens) and keep a weekly probe test T4 plus the codex_first_gate hook. Proof: probe T4 PASS, hook blocked a helper without a Codex line.
- L49: the Codex Windows sandbox cannot start Node or Edge (CreateFileMapping, Win32 error 5), even with network on. Right way: for a browser job only, run `codex exec -s danger-full-access` with a one-command brief (Saidev yes 2026-12-15). Proof: Terra ran Edge and returned a PASS verdict on the gallery page.
- L50: the first design review was too long for the owner to read. Right way: judge against the questions the report must answer, then two outputs: one HTML screen with numbered boxes on the screenshot and the top 3 fixes, and a detail file for the builder agent. Proof: owner "much better".
- L51: a 3-item pilot predicted a 58-item run. Time forecast was too high, token forecast about 10 percent low (measured 88k tokens, forecast 50k to 80k). Right way: pilot first, record seconds and tokens per step, then forecast. Proof: PLAN-template-catalog-full.md results.
- L52: `start msedge "<path>"` in Git Bash failed on a folder name with "&". Right way: PowerShell `Start-Process msedge.exe -ArgumentList ([System.Uri]$path).AbsoluteUri`. Proof: page opened.
