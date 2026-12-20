# Brief: read-only review of docs/process/how-we-used-claude-and-codex.md (Codex Terra)

Folder: this repo. You change no file. You do not commit, sign in or install anything. Deadline: 8 minutes. Write your answer as your final message only.

Skill list (own skills, plugins, project skills):
- USE code-review-and-quality: check the page against its sources, report only real findings.
- SKIP every other skill: prose review only.

Test count: not applicable, read only. No click check applies.

Read the page, then check each claim against the sources: docs/skill-lessons.md (sections "Fabric app with a saved database" and "Final polish"), docs/report-build lessons file (items L14, L19, L48, L51 and the Codex timing line), PLAN-fabric-decisions.md (the model split line), and the gate script header at ~/.claude/scripts/codex_brief_gate.sh.

Give one verdict per criterion, PASS or FAIL with the line number and the fix:
1. Every fact and number on the page matches a source. List any claim with no source.
2. A reader who has not seen the project can follow it. Mark any sentence that is cut too short to understand.
3. Plain words, sentences of 20 words or fewer, one word per meaning, no metaphors.
4. No em dashes, no employer or client name, no email, no workspace or tenant id or name.
5. It stands alone: no link or path to a file of this repo, except the gate script name.
6. Length 400 to 500 words.
Then list at most 5 wording fixes, most important first.
