# Codex brief: Step 8/12, first-time persona review of the deployed Fabric Decisions app

Real project practice: build and review as a real project would. Where this simplifies a real project, say so.
Model: gpt-6.1-terra. Read-only review. Write only docs/app/r7-persona-review-fabric.md. No code changes, no commit, no sign-in, no Fabric calls, no browser.

## Persona
You are a category manager who has never seen this screen. A colleague sent you the link. You sign in with your work account, look at bundle and return numbers, and are asked to pin proposals so your team can approve them. You have 5 minutes.

## What to read
Screenshots of the deployed app (taken in Edge at 1366 px, signed-in name replaced by "signed-in user"): docs/proofs/fabric-decisions/review/01-explorer.png, 02-decisions-columns.png, 03-history.png, 04-analyst-view.png, 05-pin-form.png, 06-night.png. Also read docs/proofs/fabric-decisions/README.md (what the app saves and refuses) and docs/app/r6-handoff.md (limits).

## Questions
1. In the first minute, do you understand what is saved, where, and who can see it? Quote the exact words on screen that help or fail.
2. The "Viewing as" picker sets your role. The saved line shows the signed-in name plus the role. Is that clear, or does it look like anyone can claim any role? 
3. History is append-only (no edit, no delete). Does a user learn that before a mistake? What happens if you pin a typo?
4. What do you see when saving fails (refused role, offline, expired sign-in)? Is the message next to the action and in plain words?
5. Test data: two proposals named TEST. Does the drawer stay readable with many cards? Anything that breaks at 20 or 200 proposals (long lists, no search, no filter)?
6. Anything on the Fabric parts (sign-in page, loading, "Saved to Fabric" footer, empty state) that feels unfinished next to the polished explorer.

## Output (docs/app/r7-persona-review-fabric.md)
Top 5 problems ranked by harm to a first-time user. For each: what you saw (screenshot name), why it hurts, one concrete fix (small enough for one code round), effort S/M/L. Then up to 5 lower items. Then what is good and should not change. No dashes as punctuation (use commas or full stops).

## Done when
- The file exists with the sections above and every problem cites a screenshot or file.
- stdout ends with the top 5 titles and what you could not judge from screenshots.

Skill list (use or skip, with reason):
- USE `signature-design-system` (check the Fabric parts against the same light and night look).
- SKIP all Fabric, Power BI, Jira, email, LinkedIn skills and all build skills: this is a read-only review.
Rules: never run bare python or node. No em or en dashes in any file.
