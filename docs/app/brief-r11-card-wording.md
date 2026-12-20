# Brief r11: shorter wording on saved decision cards (Codex Terra)

Folder: apps/bundle-explorer-fabric (branch feature/10-bundle-explorer). Plan: PLAN-final-polish.md, Step 3 (card wording item). Read docs/app/r10-handoff.md first: round r10 changed the same area.
You do not deploy, sign in, push or install packages. Deadline: 20 minutes. Do not commit.

Skill list (own skills, plugins, project skills):
- USE impeccable: shorter, clearer text on cards.
- USE test-driven-development: failing test first, then the code.
- SKIP shadcn, security-and-hardening, frontend-ui-engineering: not needed for a wording change.

Test count: before = the count r10 reports in its handoff. Report the real count before and after. After must be higher or equal with new tests added.

Problem (owner, 2026-12-20): saved decision cards in the drawer are too wordy. Example now: a title, "Expected result: ...", then one long evidence line ("Touring Bikes + Helmets . 2013 . All countries . 885 of 2154 orders (41.1%) . 304 first-time buyers . 0 of 267 eligible returned within 90 days (0.0%) . Data through 2014-01-28"), then "Proposed by <email> (self-selected role: Category Manager) . date", then comment lines and "Approved by ..." lines each with the same long author wording.

Do:
1. Evidence becomes 2 or 3 short lines (for example: pair and filters; orders and share; returns with the group size and the window). Keep every number that is shown now. Keep the small-group caution if the group is small.
2. Author lines become one short line: name or sign-in short form, the role with the label "demo role", and the date and time. Same short form for every entry on the card (propose, approve, reject, comment).
3. Keep stored payloads, field names and the CSV columns unchanged. Old saved rows must still show.
4. Keep the existing label that the role is self-selected, in a shorter form.
5. Tests for the new wording and for an old row.

Gates before you stop: npm run test, typecheck, build and lint pass (workspace scripts), results quoted. No em dashes. No employer name, email or id in files you write.
Append a short section to docs/app/r10-handoff.md named "r11 card wording" with the changes and test counts. Do not commit.
