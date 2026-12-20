# Lessons for our own skills (build at the end of Phase 1)

Decision (2026-11-30, Saidev): "Yes, collect lessons and build it at the end of Phase 1."
Target: project skills in `.claude/skills/<name>/` in this repo, each with its tested script bundled.

## profile (from baraa-profile, Step 2)
Source of each lesson: Codex reviews of commits 61e604a and 30f6bb3.
1. Bundle one tested profiler script. Do not write a new script on each run.
2. Count key duplicates only on rows that have a key. Count null keys apart.
3. Check duplicates row-wise on the key columns. Do not join keys into one string.
4. Mask personal data before it reaches ANY file, not only the HTML page.
5. Write strict JSON: missing values become null, `allow_nan=False`.
6. Validate a value before you compare it (dates: parse first, count malformed values apart).
7. Keep out-of-range dates visible (year 9999 overflows pandas datetime). Record the as-of date of the run.
8. Use one rule for each calculation, and report missing values apart from wrong values.
9. Every sentence in a finding comes from the facts. No blanket claims such as "all" or "complete" unless a count proves it.
10. Run a review (Codex) and wait for its result before anyone reads the report.

## layer build (from silver, Step 4, 2026-12-07)
Source: 08_learnings/2026-12-07.md (four Codex fix rounds, first Fabric run).
1. Write a design sheet and agree it before any build brief. The silver brief had no design, so it took four fix rounds.
2. Every brief uses the brief template, with an acceptance list and one review round.
3. Write expected numbers before the first run.
4. No extra features beyond the brief (the silver started marker caused three review findings).
5. All or nothing across the layer, append-only log, shared logic written once.
6. Run in Fabric early: reviews find theoretical problems, a live run finds real ones.

## Fabric app with a saved database (Steps 3 to 8 of the Decisions plan, 2026-12-19)
Source: this build, with live checks on the deployed app.
1. A tenant-admin call returned 403 for a non-admin. Read the same fact another way: items that already exist in the workspace show the feature is on.
2. Use the in-project Rayfin skill and the docs inside the installed packages. Never answer Rayfin details from memory.
3. Test the policy against the deployed app, not only in unit tests. Unit tests passed while an owner could still change any field of their own row, including the owner. The fix was to give no update or delete right at all (append-only).
4. Any signed-in user can write rows, so the reading side must skip bad rows. One orphan comment made the whole app fail to load for everyone. Skip unreadable rows and test it.
5. The status command of the CLI printed the database of another app in the workspace. Read the items API before you trust a name.
6. A screenshot can leak the work email. Replace names on screen before the screenshot, and check before the first commit. Rewrite an unpushed commit if a leak got in.
7. The Codex image flag takes many values and swallowed the prompt ("No prompt provided"). End the flag list with `--`.
8. A brief that contains a link, npm or node_modules switches the gate to full access. Keep review briefs free of those words to stay in the sandbox.
9. Cross-owner tests need a second signed-in user. With one identity, remove the edit right and prove the operation does not exist.
10. The role is a picked persona, not a verified claim. Say so on screen and in the handoff. A real project maps roles from Entra groups.


## Final polish of the Fabric app and its README screenshots (2026-12-20)

Quick rules first, then the stumbles.

- Measure the last piece of content, not the container. A layout check that compares column bottoms passed while the right panel still held 170 px of empty space.
- Choose the screenshot data before you take the shot. The default selection showed 0.0% and a Touring group with no returns. Pick a selection with real numbers, then look at every image.
- A fixed side drawer needs a viewport screenshot. A full-page shot cut the drawer at the screen height.
- Redact with a persona name that fits the screen (the drawer header says Mira Cole), not a word like "demo". The blocked words come from an environment variable, never from the repo.
- Do not judge a library repo with "can it help". List your pain points, then give each one a verdict: adopt the rule, copy the pattern, install, or skip.

Stumbles

1. Layout check passed, page still looked half done.
   - Wrong turn: trusting equal column bottoms.
   - Right way: also measure the gap between the last visible content and the panel bottom (round r14).
   - Proof: screenshot 01 before and after in docs/proofs/fabric-decisions/readme-shots/.
2. Hero screenshot showed an empty ring.
   - Wrong turn: taking the default selection. The Touring pair has no returns in 2013 at 180 days.
   - Right way: the script selects Mountain + Helmets with compare on, and skips any country whose ring reads N/A.
3. Brief gate refused read-only briefs.
   - Cause: the words "fix round" and "motion" in a read-only brief trigger the test-count and click-check lines.
   - Right way: add a one-line "Test count: not applicable, read only" and "No click check applies" to such briefs.
4. A commit made inside a background command did not start the review hook.
   - Right way: start the review by hand with a read-only Terra brief and read the result before the next commit.
5. The web-fetch helper agent was blocked by the Codex-first rule.
   - Right way: send web reading to Terra through the brief gate. It reads pages and writes nothing.
6. Old saved decisions with a 60-day window left the new two-button picker with no Tab stop (found by the independent review, fixed in r13).
   - Right way: when you remove an option, test the old data that still uses it.


## Architecture page and process page (Steps 10 and 11, 2026-12-20)

Quick rules first, then the stumbles.

- Run the Archify finalize command, then read the crossing report. It passed all gates but still named one line crossing. Move the node that owns the crossing line, then finalize again into a new review folder.
- A skill named in a Codex brief may not exist for Codex. Terra reported "skill not found" twice and worked from the brief text. Put the rule itself in the brief, not only the skill name.
- A read-only reviewer can only check claims against the sources you name. Name every source, including the project rule files, or it marks true claims as unsupported.

Stumbles

1. The first finalize passed, but a dashed "reads rows back" line crossed the "builds" line.
   - Right way: put the Claude node under the SQL database so both dashed lines run straight up.
2. Terra's first draft was too clipped to read ("Fix rounds have numbered short briefs").
   - Right way: the brief asks for sentences of 20 words or fewer, so ask for full sentences too, and have Claude edit the draft once after the review.
3. The review marked the three-skill limit and the pre-commit review rule as unsourced.
   - Cause: those rules live in the project and global rule files, which the review brief did not list.
4. The first draft brief had the words "npm" and "node_modules" (describing the gate). The gate would have switched the run to full access.
   - Right way: describe them as "a package manager" and "a package-folder name", then check the brief with grep before the gate runs.
5. A cleanup of the Archify temp folder was held by a command guard. Leave such a folder out of the commit instead.

First-time reader test of the architecture picture (2026-12-20)

- Terra read the picture cold and gave MOSTLY CLEAR twice (v2, v4). The v5 edits were not re-tested.
- Archify dataflow node tags do not show on the picture. Put facts the reader needs (where a part runs) in the sublabel, which fits about 20 characters.
- The export-svg command refuses to overwrite a file. Export to a temp path, then copy.
- A PNG crop larger than the window needs fullPage with clip in the screenshot call.
- Open gap: Archify dataflow has no outline for "build time". The legend, the "(build)" labels and a card carry that message instead.
- Archify node tags show as a second text line in the viewer, not in the exported PNG I first checked. Check the viewer too. Better: use no tags when the sublabel already says it.
- Owner test (2026-12-20): "why not connect to the model?" A picture must say why a design choice exists, or a reader invents a reason. Added a card for it.
## live read spike (from the live-model spike, 2026-12-20)
Source: docs/notes/spike-live-model.md.
1. A copied Rayfin app carries `rayfin/.deployments.json` and `rayfin/.env`. They point at the original deployed item. Empty both before any `rayfin up` in a copy, then run `rayfin up -n` and read the planned item name.
2. `rayfin connector add` writes the workspace and item ids into `rayfin.yml`. Keep a placeholder in git.
3. Row-level DAX inside a connector query: extension columns of a table variable vanish after context transition inside CALCULATE. Copy the value into a VAR first (`VAR f = [@First] RETURN CALCULATE (...)`).
4. Validate each DAX file by REST against the known numbers before any page work. All three passed on the first page run.
5. `codex exec` outside a git folder stops with "Not inside a trusted directory". Add `--skip-git-repo-check` for a copy folder.
6. Playwright `waitForFunction` text tests: `innerText` has line breaks, so use `[\s\S]*`, not `.*`.
7. A signed-in user without model access cannot be tested with one account. Plan a second account before the spike.
8. The deploy result shows `skipped, non-graphql-connector` for a semantic model connector. That is normal. Prove the connector with a live query, not with the deploy status.
9. DAX: filtering Sales does not filter Product or Customer (the filter flows the other way). To list products or the country of a customer inside a Sales filter, use `SUMMARIZE ( Sales, Product[Subcategory] )` or `LOOKUPVALUE`, not `VALUES ( Product[...] )`.
10. DAX: `BLANK () - date` is a negative number, not blank. Test the blank before the subtraction.
11. DAX: `GROUPBY` aggregates must be plain `SUMX/MINX ( CURRENTGROUP (), column )`. No VAR, FILTER or nested logic. Its output loses lineage, so `NATURALINNERJOIN` on its key fails with "No common join columns".
12. A per-customer `CALCULATE` over 18k customers costs about 3 s per lookup column. Put per-customer facts in the model, not in the query.
13. In DAX, check each new query row by row against the table it replaces before writing app code. The five live queries matched the old snapshot on 707 rows with 0 mismatches.
14. A deploy from a work copy that holds the real item's deploy record updates the real item. Run `rayfin up -n` first and read the item name.
15. The 826 of 7,500 figure appears only in the 90 day window with Compare on. A proof script must set both before it reads the page.
