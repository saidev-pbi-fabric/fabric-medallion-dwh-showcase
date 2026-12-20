# Proofs: Fabric Decisions app (2026-12-19)

Test rows stay in the database on purpose. Each row text starts with TEST and a run marker.

## Saved through the deployed app, read back with SQL
- Run R1 and run R2: one pin (Category Manager), one approve (Sales Lead), one comment (Analyst), each saved in the deployed app by a signed-in user.
- sql-readback-final.txt: all rows read from the app's SQL database with a read-only SELECT. Compared with what was entered: kind, role, country, by, text and time match. The owner column holds the signed-in user's id (first 8 characters shown). The signed-in name is replaced by a label in the file.
- After a page reload the app shows the saved decisions again (reload read-back in the script output, screenshots run-*.png, probe.png).

## Refused (negative-tests-after-fix.txt)
- A forged owner: refused. B and C, a role that is not allowed for the action: refused. No such row exists in the database.
- Edit or delete of a row: the update and delete operations do not exist in the API, so a cross-owner edit and an own-row edit are both refused. Only one signed-in identity was available, so a second real user was not used.

## Two defects found by these tests, fixed, redeployed
1. Before the fix, an owner could change any field of their own row, including the owner. The first run left one row with a forged owner (kept as evidence). Fix: removed the update and delete rights, the history is now append-only. Test added.
2. A comment pointing at a missing proposal made the whole app fail to load for everyone. Fix: the list skips unreadable rows. Two tests added.
Test count: 118 before these fixes, 120 after, 0 failed.

## Known limit
The role (Category Manager, Sales Lead, Analyst) is a persona the user picks. The database checks it matches the action but cannot prove who the person is. A real project would map roles from Entra groups.
