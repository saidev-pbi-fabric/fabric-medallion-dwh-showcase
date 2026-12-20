# Lesson pack outline: checks after a data load (draft 2, 2026-12-08)

Goal: a tool-neutral lesson pack that teaches post-load validation across bronze, silver and gold. Our project is the worked example. The pack is uploaded to a ChatGPT tutor project.

Tags: [live] = read from our SQL files. [general knowledge] = outside claim, not verified.

## Parts

1. Why check. "Loaded" does not mean "right".
2. Kinds of checks.
   - Row counts
   - Duplicates and keys
   - Blanks and formats
   - Value ranges
   - Links between tables
   - Totals that match the layer below
   - Added in draft 2: freshness (did the data arrive on time), schema drift (did the source add, drop or rename a column), reruns (does loading twice create duplicates).
3. Stop or warn. Three tests: does the damage spread downstream, can someone fix it, is it a known source fault. Example: a birth date over 100 years old is a warning.
4. Each layer. Bronze: did everything arrive? Silver: did the cleaning rules work? Gold: are the keys, grain and totals right for reports?
5. After a failure.
   - Results table, gate, set-aside rows
   - Added in draft 2: who gets the alert, and how to watch a count drift over days (trends).
6. Worked example: our 45 silver checks (37 stop, 8 warning) and 6 bronze warnings, grouped by kind.
7. Quiz bank: short spoken questions, easy to hard.

## Open question for the reviewer

What topics are missing or weak for someone new to the subject?
