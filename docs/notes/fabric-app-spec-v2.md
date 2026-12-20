# Fabric app spec v2: Country Control File (DRAFT for owner lock)

Date: 2026-12-19. Replaces fabric-app-spec-DRAFT.md (that draft was a chart story, which a report can also do).

## 1. Goal
One Fabric app on sm_dwh_sales that does what a Power BI report cannot: a manager reads the evidence for one country, sets 2014 targets, raises actions, and a reviewer signs off. The app saves every decision. Built by Claude and Codex only.

## 2. Viewer and decision
- Country sales manager (fictional): "What changed in my country, and what is my 2014 target?"
- Sales director (fictional reviewer): "Do I approve these targets and actions?"

## 3. Screen (one screen, country picker at the top)
1. Finding headline: up to 3 rule-based sentences with their numbers (section 5).
2. Key-number strip: 2013 sales, orders, sales per order, buyers, each with the 2012 change.
3. Category table: 2012, 2013, change, for Bikes, Accessories and Clothing.
4. Target grid: 2013 base and an editable 2014 target per category, with the difference.
5. Action queue: "Raise action" button, then a list of open actions (category, text, author, time, status).
6. Sign-off panel: reviewer approves or reopens the country's targets. History list below.
Country n/a stays visible as its own group. 2014 actuals are partial and are not shown as a year.

## 4. Data
Reads (DAX through the Rayfin semantic model connector, aggregated only): Sales, Orders, Buyers, Sales per Order, Sales 2012, Sales 2013, Sales Change, by Customer[Country] and Product[Category]; top gainers and decliners by Product[Product Name].
Saves (Rayfin data, append-only, never update or delete):
- Target: country, category, amount, note, author, time.
- Action: country, category, text, author, time.
- SignOff: country, action (approve or reopen), note, author, time, target ids.
Model change: none planned. If a new measure is needed, it is added without changing existing measures or report visuals.

## 5. Finding rules (fixed, tested)
- R1 Volume vs value: sales change and order change have opposite signs. Example 2012: sales -17%, orders +48%.
- R2 Leader share: one category holds 50% or more of the country's 2013 sales.
- R3 New line: a category with under 1% of sales in 2012 and over 5% in 2013.
- R4 Top mover: the largest product gain and loss in the country, 2013 vs 2012.
Show at most 3. Each sentence shows its numbers. No cause words ("because").

## 6. Build
- Start from the tested Caldova Finance IBCS patterns (store, entities, sign-off lock) and the Finance Analytics insight rules. React, Vite, Tailwind.
- Build path: the npm Git Bash fix handles the "&" in the path.
- Demo mode with a bundled snapshot of real model numbers, plus live mode on the connector.

## 7. Done when
- The app runs in Fabric on sm_dwh_sales in live mode, and shows live numbers.
- Every number on screen matches an independent DAX query (script check, all PASS).
- A target, an action and a sign-off save, and they show after a page reload.
- Unit tests pass for the 4 finding rules.
- 3 proof screenshots in docs/proofs/fabric-app/ with a README.
- No tenant ids, tokens or employer names in the repo files.

## 8. Course simplifications
Fictional roles, one reviewer, client-side sign-off lock (a real project enforces it on the server), no row security per country.

## 9. Open questions for the owner
1. Lock this screen and these 4 rules?
2. Reviewer role: Saidev's own account plays both roles for the demo. OK?
