# Brief: draft the page "How we used Claude and Codex" (Codex Terra)

Folder: this repo, branch feature/11-process-pages. You write one file: docs/process/how-we-used-claude-and-codex.md. You do not deploy, sign in, push, commit or install packages. Deadline: 10 minutes.

Skill list (own skills, plugins, project skills):
- USE documentation-and-adrs: short page, decisions with their reason.
- SKIP humanizer: Claude runs it after your draft, so do not try to imitate it.
- SKIP every other skill: no code is written.

Test count: not applicable, prose only. No click check applies.

Reader: a technical peer who wants to copy the way of working. The page will later move into a separate process repo, so it must stand alone: do not link to other files of this repo, and do not use file paths except the names of scripts in the section "Brief gate". Plain words, short sentences (20 words or fewer), one word per meaning, no metaphors, no em dashes, no employer name, no email, no workspace or tenant name or id. Use "Claude" and "Codex" with the model names Terra and Astra. Total length: 400 to 500 words, headings and short bullets, no table.

Sections, in this order, with the facts to use. Use only these facts. Do not add numbers or claims that are not listed.

1. What this page is: one or two sentences. The project is a small Fabric app built as a learning project with Claude and Codex together.

2. Model split
- Codex model Terra does all Codex work: code, tests, reviews, persona reads and screenshots. Decision of the owner, 2026-12-19: Terra is cheaper and capable enough, so use it everywhere.
- Codex model Astra is the fallback. Use it only if Terra fails a hard step after fix rounds, and tell the owner first.
- Claude (Sonnet 5.5) orchestrates. It splits the job, writes the briefs, runs every command that needs a sign-in, runs the checks, and reads the saved database rows back as proof.
- Earlier in the project the split was by job type (small models for reading, a larger one for builds). We moved to one model to keep cost and the number of moving parts down.

3. The brief gate
- Every Codex brief goes through one script, `codex_brief_gate.sh`. It refuses a brief that has no skill list (use or skip, per skill), a fix brief with no test count before and after, or a motion brief with no click check with reduced motion on and off.
- It adds two standard lines to every brief: build and review as a real project would, and never run bare python or node, write a script file instead.
- It picks the sandbox: a brief that needs the web, a package manager, a script runtime or a browser runs in full access, with a path limit in the prompt. Every other brief stays in the sandbox.
- At most three skills per brief. No blind retries: find the cause first.

4. The review loop
- Terra builds. Terra then reviews read-only. Its own review is not enough, so a second independent review runs before each commit. Claude reads the result before the next commit.
- A persona review: Terra uses the app as a first-time user and reports where it got stuck.
- Fixes go in numbered rounds, each with its own short brief (this project reached round 14). Round 13 fixed a real bug found by the independent review.
- The check that matters most runs on the deployed app, not only in unit tests.

5. Token lessons
- Build groups of 2 to 5 visuals in one run, not one visual per run. Prove the hard pattern once, then copy it.
- A build of 6 to 14 visuals took 61 to 177 seconds of Codex time. Input was 0.35 to 1.7 million tokens, over 90% cached.
- Count the limits in a brief before you send it. Two runs stopped after about 43 thousand tokens because the brief said "9 visuals" and "limit of 8".
- Run a pilot first and record seconds and tokens per step. A 3-item pilot predicted a 58-item run: time was forecast too high, tokens about 10% too low.
- Test a capability cheaply before you plan around it. Claude once planned helpers to read 29 posts because it assumed Codex had no web access. One small Codex run read a post for 11 thousand tokens.

6. What broke (real failures)
- Unit tests passed, but on the deployed app an owner could still change any field of their own row, including the owner. Fix: give no update or delete right at all (append-only).
- One orphan comment made the whole app fail to load for everyone. Fix: skip unreadable rows on read, and test it.
- A screenshot showed a work email. Fix: replace names on screen before the shot, and check before the first commit.
- A layout check passed while the right panel still held 170 px of empty space. Fix: measure the last piece of content, not the container.
- The hero screenshot showed an empty ring because the default selection had no data. Fix: choose the data first, then look at every image.
- A brief that held a web link or a package-folder name switched the gate to full access. Fix: keep review briefs free of those words to stay in the sandbox.
- A Codex image flag swallowed the prompt ("No prompt provided"). Fix: end the flag list with `--`.
- A commit made inside a background command did not start the review hook. Fix: start the review by hand and read it before the next commit.

7. Take-away: three bullets the reader can copy (a gate script for briefs, an independent review before each commit, a lessons log written the same day).

Write the file with the exact title "How we used Claude and Codex" as the first line (# heading). Do not commit.
