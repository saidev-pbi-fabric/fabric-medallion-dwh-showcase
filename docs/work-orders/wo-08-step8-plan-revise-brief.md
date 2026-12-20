# Work order: revise the Step 8 plan after cold review 1

Real project practice: build and review as a real project would. Where the course simplifies, say so in the plan.

Edit only `docs/step8_plan.md`. Read `docs/work-orders/wo-08-plan-cold-review-1.md` (verdict GAPS, 11 findings) and the plan. For each finding, either change the plan to fix it or write in the plan why it is out of scope (a named scope decision for the owner, not a silent skip). Then add a short section at the end, "Review log", with one line per finding: fixed, scoped out (with the owner question number) or disputed (with reason).

Facts you must use (verified live 2026-12-14, `docs/proofs/07_orchestration/README.md` is updated): the alert text now names the failed step, error text, run id, time and a run link, proven by run 962f870b. So finding 1 is about making "required alert content" an explicit pass rule, and the old limit in the plan about missing step names is out of date: fix it.

Hard rules: every check has an expected value with its source, a named actor who can really run it (Codex has no `az` login and cannot call Fabric REST), a pass rule that cannot pass when evidence is missing, and an evidence file path. Every claim in the write-up outline is conditional on named checks passing. Each evidence item is bound to a run id and input fingerprint. Add a decision owner and a stop rule for each check failure. Do not decide owner questions: list them. No em dashes, no invented numbers, no employer names. Touch no other file. Finish with a short handoff: what changed, what stays open.
