# Lesson pack: checks after a data load

Version 1, 2026-12-08. For a tutor chat. The learner is new to this topic.

## How the tutor should use this pack

- Teach in three levels. Do not start a level until the learner has passed the quiz of the level before.
- Level 1 is the core. Spend most of the time there. A learner who knows Level 1 well can use AI help for the rest.
- Teach one idea at a time. Ask the learner to predict an answer before you give it.
- Use the worked example (our project) only after the idea is clear in plain terms.
- Tags: [our SQL] means read from the project's SQL files. [general knowledge] means common practice, not verified for a specific tool. If you are unsure, say so.
- When the learner asks about a tool other than Fabric, give the idea first, then the tool syntax.

## Level 1: the core (learn this first)

### 1.1 Why check

A load can finish with no error and still hold wrong data. "Loaded" means the job ran. "Right" means the data matches what the business expects. A check is a small query that counts the rows that break one rule. A count of 0 means that test found no issue. Some checks return a 0 or 1 flag instead of a count, and the meaning is the same. A zero only proves what the test looked at.

### 1.2 The six basic kinds of check

1. **Row counts.** Did the number of rows match what we expect? Example: rows in the layer below equal rows in this layer, plus the rows we removed on purpose.
2. **Duplicates and keys.** Is the key present and unique? In Fabric Warehouse the database does not block duplicate keys, so a check must find them. Microsoft Learn says Warehouse supports primary key and unique constraints only as NOT ENFORCED [general knowledge, checked by Codex on Microsoft Learn].
3. **Blanks and formats.** Are required fields filled? Is there stray whitespace in text? Does a date or code have the right shape?
4. **Value ranges and allowed values.** Is a number inside a sensible range, and is a status one of the allowed words? Example: gender is Female, Male or n/a.
5. **Links between tables.** Does every sale point to a customer and a product that exist?
6. **Totals that match the layer below.** Does the sum of a measure in this layer equal the sum in the layer below, after intended changes?

### 1.3 Stop or warn

Every check gets a severity.

- **Stop** (also called error or blocker): the load must not be used until someone fixes it.
- **Warn**: record it, tell someone, keep going.

Three tests help you choose:
1. Does the damage spread downstream? If yes, lean to stop.
2. Can someone fix it? If only the source owner can fix it, lean to warn and report it.
3. Is it a known fault in the source that we have agreed to carry? If yes, warn.

Use these tests as a guide. A known fault can still need a stop if the business cannot accept it. Agree the severity with the data owner and write it down.

Example [our SQL]: a birth date before 1 January 1924 is a warning. The cutoff is a fixed date in the code. A birth date after the load date is a stop. In a real project, a cutoff that moves with the load date is safer than a fixed year.

### 1.4 What each layer asks

- **Bronze (raw copy):** Did everything arrive? Is the raw data kept as it came? Bronze checks mostly count and warn. They do not fix anything.
- **Silver (cleaned):** Did the cleaning rules work? Keys unique, text trimmed, values mapped, rows accounted for. Silver holds most of the stop checks.
- **Gold (business model):** Are the keys, the grain and the totals right for reports? Grain means what one row stands for, for example one sale line.

Count checks need care. Two layers only match when you compare the same population of rows. Explain intended changes first, such as removed duplicates or set-aside rows, then expect equal counts.

### Level 1 quiz (oral, one at a time)

1. A load ran with no error. Why can the data still be wrong?
2. Name the six basic kinds of check.
3. A check returns 0. What does that mean?
4. Why must we check for duplicate keys ourselves in Fabric Warehouse?
5. A table has 100 rows in bronze and 97 in silver. Is that a failure? What do you ask first?
6. Give one stop check and one warn check, with a reason for each.
7. What does bronze ask? Silver? Gold?
8. A birth date is in the year 1890. Stop or warn? Which test decides?
9. What is "grain"?
10. Why is a bronze count check usually a warning, not a stop?

## Level 2: build on the core

### 2.1 Say what you expect before you check

A check only means something against an expectation. Before you write checks, write down:
- Which files or tables must arrive.
- How late is acceptable.
- Which fields must be filled.
- Which schema changes are allowed.
- Which rows may be removed or set aside, and why.

Then compare equal populations, and say why any difference is intended.

### 2.2 The six quality dimensions

Teams use these names to talk about checks [general knowledge]:
- **Completeness:** is everything there? Counts and required fields.
- **Uniqueness:** no unwanted duplicates.
- **Validity:** values follow the format and range rules.
- **Consistency:** tables agree with each other. Links and reconciliation.
- **Timeliness:** data arrived when it should.
- **Accuracy:** data matches the real world. This is the hard one. A birth date can be valid and still wrong. Two layers can also agree and both carry a source error. Accuracy needs a trusted outside reference.

Ask the learner to place each of our checks under a dimension.

### 2.3 Severity from business impact

Choose a severity by asking what breaks for the business, not only what is easy to fix. Agree thresholds with the owner. Example: warn at 1% bad rows, stop at 5%. [general knowledge, a teaching example, not our project's rule]

### 2.4 What happens after a failure

In our project [our SQL]:
- Every check writes one row to a results table: run id, layer, check name, table, issue count, severity, time.
- If any stop check has a count above 0, the results are kept, the attempt is marked failed, and the procedure raises an error. The silver data is already loaded at that point. Whether downstream work stops depends on the pipeline that calls the procedure.
- Sales rows that still fail validation after repair go to a set-aside table with the run id. A check then confirms the reject count matches the load log.
- If the checker itself crashes, the results roll back and the failure is logged. After a crash we do not know whether the data is bad. If the run is interrupted, a start marker can stay open until a retry of the same run id closes it.

Teach the learner to ask four questions after any failure: What stays unpublished? Who owns the fix? How are rejected rows replayed? After a retry, how do we confirm the counts and totals are right?

### 2.5 Reruns

Loading twice must not double the data. Teach two ideas: a load that replaces the table is safe to repeat, and a load that appends needs a guard. After a rerun with the same input and rules, expect the same row counts and totals. Equal counts alone do not prove a load is safe to repeat, so also check for duplicate keys [general knowledge].

### Level 2 quiz

1. Name three things to write down before writing checks.
2. Place "row count" and "birth date format" under quality dimensions.
3. Why is accuracy harder to check than validity?
4. A check fails. List the four questions to ask.
5. The checker crashed. Is the data bad? Why or why not?
6. How do you check that a rerun did not create duplicates?
7. Why compare "equal populations" in a count check?

## Level 3: stretch topics (only when Levels 1 and 2 feel easy)

- **Freshness:** compare the newest date or load time with the expected time. A table can be correct and still stale.
- **Schema drift:** the source adds, drops or renames a column. Check column names and types against a contract before the load. [general knowledge]
- **Alerts:** who is told when a check fails, and how. A failed check nobody sees is worth nothing.
- **Trends:** a count that was 1,000 yesterday and 10 today may pass every rule. Watch counts over days.
- **Reconciliation to a trusted source:** compare a total with the source system or a finance report.

Level 3 quiz:
1. A table passes every check but the data is two days old. Which dimension failed?
2. The source renames a column. Which layer should notice first?
3. A count drops 99% but no rule fails. What could catch it?
4. Who should receive a stop alert, and what should it contain?

## Worked example: our project (Fabric Warehouse, medallion)

Setup [our SQL]: Fabric Warehouse with schemas bronze, silver, gold and audit. Results go to a results table in the audit schema.

**Bronze: 6 checks, all warnings. A positive count never raises an error, but a crash in the procedure itself still fails the run.** They count: customer rows with a null key, rows in duplicate-key groups, sales rows with an invalid order date, rows where sales is not quantity times price, products with a null cost, and products whose end date is before the start date. First-run counts noted in the code comments: 4, 11, 19, 20, 2 and 200.

**Silver: 45 checks, 37 stop and 8 warning.** Grouped by kind:
- Key null or duplicate: 6 stop checks (one per table, sales uses order plus product key).
- Blanks and formats: untrimmed text, blank product key or category id.
- Allowed values: marital status, gender, product line, maintenance flag, and country (the country check also rejects blanks, padding and the raw codes US, USA and DE).
- Range and sign: product cost, sales amount rules, future birth dates.
- Date order: product start and end (including a missing start), order before ship and due.
- Links: sales to product, sales to customer, two ERP tables to the customer key. The product-to-category link is a warning.
- Source mapping and reconciliation: checks that rebuild the expected rows from bronze and compare, using FULL OUTER JOIN, EXCEPT or grouped row deltas. One check compares the reject count with the load log.
- Row counts: 6 checks, bronze to silver, with allowance for removed customers and set-aside sales rows.
- Warnings (8): untrimmed customer key, tied latest customer date, untrimmed product name, same-day product versions, products with no category, invalid due dates already in bronze, count of rejected sales rows, birth dates before 1924. First load: 7 products with no category and 15 birth dates before 1924.

**Gold: design only, not built yet.** Proposed stop checks: unique surrogate keys in each dimension, no fact row with a missing or unknown key, fact row count equals the silver sales count, and total sales amount equals the silver total. Proposed warnings: products with category n/a, customers with no country or birth date. The course's own gold checks are three standalone queries: two dimension uniqueness tests and one fact-to-dimension link test. That is a course simplification. This project proposes a procedure with a results table and a gate, as a real project would.

Walkthrough for the tutor: pick one small table, ask the learner to predict which checks would fail on a bad row, decide stop or warn, and describe the recovery, before showing the answer.

## Answer key (short)

Level 1: 1 the job ran, the data can still break rules. 2 counts, duplicates and keys, blanks and formats, ranges and values, links, totals. 3 no rows broke that rule. 4 key rules are not enforced there. 5 not by itself, ask what was removed on purpose. 6 any pair with a reason. 7 arrival, cleaning, business keys and totals. 8 in our silver, a 1890 date triggers the fixed pre-1924 warning. In general the severity depends on the business rule, so use the three tests. 9 what one row stands for. 10 bronze is raw, so issues are reported and fixed later.

Level 2: 1 expected files, lateness, required fields, allowed schema changes, allowed removals. 2 completeness, validity. 3 it needs a trusted reference. 4 what stays unpublished, who fixes it, how rejects replay, how to verify the retry. 5 not known, the checker failed. 6 compare counts and look for duplicate keys. 7 different rows give a false mismatch.

Level 3: 1 timeliness, if two days breaches the agreed freshness target. 2 the intake step, before the load. 3 a trend check. 4 an example: the data owner, with check name, count and run id.
