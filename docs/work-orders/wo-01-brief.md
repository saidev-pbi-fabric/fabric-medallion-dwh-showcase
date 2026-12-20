# Brief for Codex: privacy check on every pull request (work order 1)

Folder: the repo root. You are on branch `feature/wo-01-privacy-check`. Do not commit. Do not switch branch.
Create ONLY these files:
- `.github/workflows/privacy-check.yml`
- `scripts/ci/privacy_check.py`
- `scripts/ci/test_privacy_check.py`
Never run bare `python` or `node` or any interactive program. Run scripts by path only.
No em dashes in any text you write. Every script starts with a header comment: what it does, prerequisites, how to run, expected output.

## Goal
GitHub runs one check on every pull request into `dev` or `main`, and on every push to those branches.
The check fails when a commit uses the wrong email, or when a changed file or a commit message holds a blocked word.

## Rules for the script (`privacy_check.py`, Python 3 standard library only)
1. Input: a commit range `BASE..HEAD` as one argument. The workflow passes the pull request base and head SHAs
   (for a push event: `github.event.before..github.sha`; if `before` is all zeros, check only `github.sha`).
2. Email rule: every commit AUTHOR email must match `^\d+\+saidev-pbi-fabric@users\.noreply\.github\.com$`.
   The COMMITTER email must match the same pattern, or be exactly `noreply@github.com` (GitHub web merges).
3. Blocked words: read env var `BLOCKED_WORDS`, a comma-separated list. Match case-insensitive, as plain text.
   If the env var is missing or empty, FAIL with the message "BLOCKED_WORDS secret is not set". Never pass silently.
4. Scan: the added lines of every file changed in the range (`git diff BASE HEAD`, skip binary files),
   and every commit message in the range.
5. Output: never print a blocked word or the env var value. Print only: file path and line number,
   or commit short SHA, and the text "blocked word found". For email failures print the short SHA and the bad email.
6. Exit 0 when clean, exit 1 on any finding. End with one summary line: `PRIVACY CHECK PASS` or `PRIVACY CHECK FAIL: N findings`.

## Workflow (`privacy-check.yml`)
- Triggers: `pull_request` to `dev` and `main`, `push` to `dev` and `main`.
- `actions/checkout` with `fetch-depth: 0`.
- Pass the secret as env: `BLOCKED_WORDS: ${{ secrets.BLOCKED_WORDS }}`.
- Run the script by path with `python3`. Permissions: `contents: read` only.

## Tests (`test_privacy_check.py`, `unittest`)
Build a temporary git repo in a temp folder for each case. Cover: clean pass, bad author email, web-merge committer allowed,
blocked word in a file line (case differs), blocked word in a commit message, missing BLOCKED_WORDS fails,
and the blocked word never appears in the script output. Use a made-up word such as `acmecorp` in tests.

## Done when
- `python3 scripts/ci/test_privacy_check.py` (or `python` if `python3` is missing) passes. Paste the last lines.
- `git status --short` shows only the three new files.
- Your final message lists what changed and what you could not verify. Under 120 words.
