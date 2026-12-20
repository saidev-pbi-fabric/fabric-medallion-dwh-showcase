# Codex build brief template

Claude fills this in before sending a build brief to Codex. Replace the gold examples with the approved details for the work. Use the gold design sheet after the owner approves it.

## 1. Goal, branch, and allowed files

State the goal, branch, and exact files Codex may change. Include "Do not commit."

Gold example. Write the gold table, load, and check scripts on `feature/05-gold`. Write files only. Touch only the three paths in section 5. Do not commit.

## 2. Real project practice

Copy this line verbatim and name what the course simplifies and what a real project does instead.

`Real project practice, not course shortcuts: where the course simplifies, the brief must say so and say what a real project does instead.`

Gold example. The course builds gold views. For this warehouse, build physical tables and refresh them together so a failed load leaves the last good data in place.

## 3. Design summary

Link the agreed design sheet and record each binding decision with the date, question, decision, and owner's exact words.

Gold example. Build `dim_customers`, `dim_products`, and `fact_sales` from silver. See the [agreed gold design sheet](../gold/gold_design.md).

| Date | Question | Decision | Owner |
| --- | --- | --- | --- |
| 2026-11-30 | How should gold be stored? | Use physical tables. "Tables for gold" (PLAN.md section 7). | Saidev |

## 4. Read first

List the repo files Codex must read before building, in order.

Gold example. Read these files in order.

1. `docs/gold/gold_design.md`
2. `PLAN.md` section 7 and `CLAUDE.md`
3. `_course/03_scripts/gold/ddl_gold.sql` and `_course/04_tests/quality_checks_gold.sql`
4. `sql/04_silver/01_create_silver_tables.sql` and `sql/04_silver/02_load_silver.sql`
5. `sql/03_bronze/02_create_audit_tables.sql` and `docs/naming_conventions.md`

## 5. Files to write

Number the files by run order. Each file must start with a header comment that says what it does, what it needs, how to run it, and what it produces.

Gold example. Add that header to each script and run the scripts in this order.

1. `sql/05_gold/01_create_gold_tables.sql` creates the approved gold tables and the load log.
2. `sql/05_gold/02_load_gold.sql` defines `gold.load_gold`. Run it after silver checks pass.
3. `sql/05_gold/03_check_gold.sql` defines `gold.check_gold`. Run it after the gold load.

## 6. Design rules

State how the build will update the whole layer in one transaction, keep the log append-only, write shared logic once, and stay within scope. For Fabric Warehouse T-SQL, use no cursors. If unsure about support, use the plain form and say so in the handoff.

Gold example. Load all gold tables in one transaction. Roll back the whole load on any error, then append a failure row to the log. Keep previous log rows. Define each shared rule once. Add only what this brief asks for. Use plain Warehouse T-SQL with no cursors. Note any syntax you simplified because support was unclear.

## 7. Acceptance list

Number the checks so a reviewer can verify each by reading the files, without running SQL. In one review round, give a verdict for every item.

Gold example. Mark each item Pass or Fail in the same review and cite the file and line.

1. All three scripts exist and each header covers all four required points.
2. The table script creates the physical tables listed in the approved design.
3. One transaction covers every gold table write. The error path rolls it back.
4. The load appends log rows and retains earlier attempts. Failure logging follows rollback.
5. Each shared rule has one definition. The SQL uses no cursors and adds no features outside the agreed design.
6. The check procedure writes results to `audit.dq_results` and throws when a stopping check fails.

## 8. Expected numbers

Name the file where the owner will record expected counts and their sources before the first run.

Gold example. Before the first run, record the expected row count for each table and the expected check counts in `docs/gold/expected_numbers.md`. Derive row counts from the silver baseline and gold rules. Record zero orphan sales as the target for the stopping check.

## 9. Failure drill

Give the run owner one failure to test on a copy, with the expected result. Never run the drill on real data.

Gold example. Load a baseline in a Warehouse copy with test data. Force an error after the first gold table write in the copy's loader. Check that every gold table matches the baseline, the failure was logged, and earlier log rows are still present.

## 10. Handoff

Use at most 8 lines. List files written, doubts, acceptance criteria not met, and where the course practice differs.

Gold example. Wrote the table, load, and check scripts listed in section 5. No doubts or unmet review criteria. The course uses views. This build refreshes physical tables together. The copy drill is pending.

## 11. Fixed safety lines

Copy these lines verbatim into every brief.

Gold example.

Never run bare python or node or an interactive program.  
Never kill a process you did not start.  
No em dashes.  
No employer names.
