# Brief for Codex: colour the Codex status row (work order 0)

Folder: your working folder is the git repo `~/.claude/my-mods`. You are on branch `codex/status-row-colours`.
Do not commit. Do not switch branch. Edit ONE file only: `codex-model-band/hooks/register.tsx`.
Never run bare `python` or `node` or any interactive program. Write no new files except that edit.
No em dashes in any text you write.

## Goal
The Codex row (row 2) is all grey. Make it coloured like the Claude row in the sibling mod.
Reference to read first: `session-cost/hooks/register.tsx` (`colorOf`, `AMBER`, `RED`, and how `<Text color=... weight="medium">` is used).

## Changes
1. Colour each of these parts of row 2 on its own: `5h N%`, `week N%`, `context N%`. Use the same rule as `colorOf`:
   under 50 green `#3fb950`, 50 to 69 amber `#f0883e`, 70 and above red `#f85149`, unknown grey `#8b8b8b`.
   Use fixed hex colours so the app, VS Code and the terminal match. Keep the dim `·` separators.
2. Keep `Codex · model · effort` and `N k tokens` as they are (dim).
3. Show the age in plain units: under 60 minutes `Nm ago`, under 48 hours `Nh Mm ago`, otherwise `Nd ago`.
   Text stays `as of <age>`.
4. If the numbers are older than 360 minutes: show all percentages in grey `#8b8b8b` (no green, amber or red)
   and add the word `STALE` after the age, in amber `#f0883e`.
5. Do NOT add any compact hint. The context figure belongs to a finished run.
6. Keep the null case (no usage file) as it is today.

## Done when
- `git diff --stat` shows only `codex-model-band/hooks/register.tsx`.
- The file still type-checks as far as you can tell by reading (the repo has no build step you may run unless one exists in `package.json`; if one exists, run it).
- Your final message lists: what changed, what you could not verify. Under 120 words.
