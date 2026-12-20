# Codex brief: access test only (no build)

Real project practice: build and review as a real project would.
Touch nothing. Do not edit any file. Do not print the token. No commit, no push, no deploy.

Task: run `python scripts/09_app/00_codex_access_test_readonly.py` from the repo root (a script file, by path). It signs in with the Azure CLI that is already signed in and sends one read-only query to the Power BI REST endpoint (https://api.powerbi.com). Report the exact output line, or the full error text if it fails (the first 30 lines, token removed).

Skill list: SKIP all skills (a single read-only run needs none).
Done when: the report holds one line starting with ACCESS TEST PASS, or the full error text.
