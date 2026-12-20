# Codex brief: Step 8 follow-up, review the scripted walk-through of the deployed Fabric Decisions app

Real project practice: build and review as a real project would. Say where a script walk-through is weaker than a person.
Model: gpt-6.1-terra. Read-only. Write only docs/app/r9-walkthrough-review.md. No code changes, no commit, no sign-in, no browser, no Fabric calls.

## What happened
A script signed in and walked the deployed app like a first-time category manager. It opened the Decisions drawer, tried each role, tested the form (empty fields, 200 characters, saving while offline), read History, checked widths 1024 and 390 pixels, and Night mode. It wrote no database rows. Read docs/proofs/fabric-decisions/walkthrough/transcript.md (every step, the text it saw, timings, console errors) and the screenshots in docs/proofs/fabric-decisions/walkthrough/ (look at all of them). Also read docs/app/r7-persona-review-fabric.md (the earlier screenshot-only review) and docs/app/r8-handoff.md (what was already fixed).

## Questions
1. Which findings in the earlier review are confirmed, changed or disproved by real behavior?
2. New problems from the transcript: load time, the sign-in screen when already signed in, the offline message wording, the Escape key, mobile and narrow layouts, anything in the console log.
3. Judge each screenshot: broken layout, clipped text, low contrast (Night drawer), unclear labels.
4. What could a script not judge? List it so a person can check it.

## Output
Top 5 problems ranked by harm to a first-time user. For each: evidence (transcript step number or screenshot name), why it hurts, one concrete fix, effort S, M or L. Then lower items, then what is good. Then a 5-minute checklist for a real person to try (max 8 lines). No dashes as punctuation (use commas or full stops).

## Done when
- The file has all sections and every problem cites a step number or screenshot.
- stdout ends with the top 5 titles and the list of what only a person can judge.

Skill list (use or skip, with reason):
- USE `signature-design-system` (compare the look of the app parts against the same light and night rules).
- SKIP all Fabric, Power BI, Jira, email, LinkedIn skills and all build skills: read-only review.
Rules: never run bare python or node. No em or en dashes in any file.
