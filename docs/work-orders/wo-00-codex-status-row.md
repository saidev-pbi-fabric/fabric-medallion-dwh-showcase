# Work order 0: colour the Codex status row

Status: DRAFT, waiting for Saidev's yes. Nothing has run.

## Goal
The Claude status row has colour (green, amber, red). The Codex row below it is plain grey.
Make the Codex row use the same colours, and show how old its numbers are in plain words.

## Facts (checked 2026-12-06)
- [live] The Codex row comes from the mod `codex-model-band`, file `hooks/register.tsx`. It reads the newest file in `~/.codex/sessions`.
- [live] The numbers are as of the last Codex run. The screenshot showed "2500m ago", about 41 hours. So the 15% weekly figure is old.
- [live] The Claude row colours come from `colorOf` in the `session-cost` mod: amber at 50, red at 70, fixed hex colours.
- [live] Three copies of the mod exist: `~/.claude/my-mods/codex-model-band`, `~/.claude/dev-mods/<id>/codex-model-band`, `~/.claude/plugins/cache/saidev-mods/codex-model-band`.
- [unverified] Which copy is the source. Claude checks this first.

## Who does what
| Step | Owner | What |
|---|---|---|
| 1 | Claude | Find the source copy and read its git state. |
| 2 | Claude | Write a brief under 40 lines for Codex. |
| 3 | Codex | Edit `register.tsx`: colour 5h, week and context with the same thresholds and hex values. |
| 4 | Codex | Show age as hours and minutes ("41h ago"). Grey it and add "stale" when older than 6 hours. |
| 5 | Codex | No compact hint. The context figure belongs to a finished run, so a hint would mislead (Saidev, 2026-12-06). Colour only. |
| 6 | Claude | Read the diff only. Run `codex review`. Say what was acted on and skipped. |
| 7 | Saidev | Reload the app. Send one screenshot. |

## Done when
- Row 2 shows green, amber or red like row 1.
- Old numbers say "stale".
- The diff touches `register.tsx` only.

## Not in this order
- Real context use of a Codex chat. Each `codex exec` call is its own session, so the row cannot show a live chat. See the research notes.
