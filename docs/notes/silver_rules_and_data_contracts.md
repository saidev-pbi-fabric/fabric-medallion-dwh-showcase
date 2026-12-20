# Silver rules and data contracts

## Bronze and silver

Bronze keeps a near-exact copy of the source.\
It adds only data types, so you can undo any later rule by rebuilding from bronze.

Silver applies agreed rules to fix known problems.\
Silver checks show whether the data follows those rules.

## When a value has no rule

What does the value mean? The source team owns that answer.\
What should the report show? The business team owns that answer.

1. Profile the column and count the rows with the odd value.
2. Ask the source team whether the value is an error or a real value.
3. Use a short call to ask the business team how the report should treat the value.
4. Choose one action. Fix the value, keep and mark it, set the row aside, or stop the load.
5. Record the decision with its owner and date. Turn it into a silver rule and a silver check.

If nobody answers, keep the row, mark it, and tell the owner. Never guess a fix silently.

## Data contracts

A data contract records the rules two teams agree on and names who deals with a break.
The data engineer drafts it, and the data owner on each side agrees to it.

- Agree on the source contract with the source team when the source connects, before loading bronze.
  Record what arrives, the columns, what they mean, when data arrives, and how the source team announces changes.
- Set the business contract with the report owners when you agree on requirements.
  Record what gold gives them, how report numbers are defined, what checks apply, and when gold refreshes.

Those are the two contracts. Bronze and silver are internal layers. Record their rules in the rule list and enforce them with checks.

A breach is a change that breaks the pipeline or changes report numbers against the agreed rules.
Use the contract and the failed check as evidence. Tell the team what changed and which check failed.

## Worked example

The business owner approved these decisions on 2026-12-07. See the [Decisions table](../silver/silver_problems.md#decisions-saidev-acting-as-business-owner).

| Problem | Decision | Why |
| --- | --- | --- |
| 7 products have no matching category row. | Keep the category IDs taken from the product keys. List the 7 rows in a silver check. | This keeps the products available and makes the missing matches visible. |
| Some sales rows could still fail the check after repair. | Put any rows that still fail in a separate table and log the count. | The good rows can load while the failed rows wait for review. |
| 15 birth dates are before 1924-01-01. | Keep the dates and report the 15 rows as a warning. | The warning lets someone review the dates while the load continues. |

## Templates

### Decision log

| Date | Question | Decision | Owner |
| --- | --- | --- | --- |
| YYYY-MM-DD | What needs a decision? | What did we agree to do? | Who owns the decision? |

### Contract headings

- Schema
- Meaning
- Quality rules
- Delivery
- Owner
- Change process
