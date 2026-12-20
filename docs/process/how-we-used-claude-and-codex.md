# How we used Claude and Codex

We built a small Fabric app as a learning project, with Claude and Codex working together. The app shows which add-ons customers buy with a bike and whether those buyers come back. This page covers how the two tools shared the work and what went wrong.

## Model split

- Codex model Terra did all the Codex work: code, tests, reviews, first-time-user reads and screenshots. On 2026-12-19 the owner chose Terra for everything because it is cheaper and capable enough.
- Codex model Astra is the fallback. We use it only if Terra fails a hard step after fix rounds, and we tell the owner first.
- Claude (Sonnet 5.5) coordinates. It splits the job, writes the briefs, runs every command that needs a sign-in, runs the checks and reads the saved database rows back as proof.
- Earlier we picked a model by job type. One model cut cost and the number of moving parts.

## The brief gate

Every Codex brief goes through one script, `codex_brief_gate.sh`. It refuses a brief with no skill list (use or skip, per skill). It also refuses a fix brief that mentions tests but gives no test count, and a motion brief with no named click check.

It adds two standing lines to each brief: build and review as a real project would, and write a script file instead of running a bare interpreter. A brief that holds a web address, `npm`, `node_modules`, a browser name or a download runs with full access, limited by the paths the brief names. Every other brief stays in the sandbox.

Our own rules: three skills per brief at most, and no blind retries. Find the cause first.

## The review loop

- Terra builds, then reviews the result read-only.
- Its own review is not enough. A second, independent review runs before each commit, and Claude reads it first.
- Terra also uses the app as a first-time user and reports where it got stuck.
- Fixes go in numbered rounds with a short brief each. We reached round 14. The independent review found a real bug that round 13 fixed.
- The most useful check ran on the deployed app: could one user change a row saved by another? Unit tests did not answer that.

## Token lessons

- Build visuals in 2 to 5 groups, not one per run. Prove the hard pattern once, then copy it.
- A build of 6 to 14 visuals took 61 to 177 seconds of Codex time. Input was 0.35 to 1.7 million tokens, over 90% cached.
- Count the limits in a brief before you send it. Two runs stopped near 43 thousand tokens because the brief asked for 9 visuals and set a limit of 8.
- Run a pilot first. A 3-item pilot predicted a 58-item run: the time forecast came out too high and the token forecast about 10% too low.
- Test a capability cheaply before you plan around it. Claude once planned helpers to read 29 posts because it assumed Codex had no web access. One small Codex run read a post for 11 thousand tokens.

## What broke

- Unit tests passed, but on the deployed app an owner could change any field of their own row, including the owner. Fix: no update or delete right at all, so rows are append-only.
- One orphan comment made the app fail to load for everyone. Fix: skip unreadable rows when reading, and test it.
- A screenshot showed a work email. Fix: replace names on screen before the shot and check before the first commit.
- A layout check passed while the right panel held 170 px of empty space. Fix: measure the last piece of content, not the container.
- A background commit did not start the automatic review. Fix: start the review by hand and read its result before the next commit.

## What to copy

- Check every brief with a script before it runs.
- Run an independent review before each commit.
- Write the lessons log on the day each problem happens.
