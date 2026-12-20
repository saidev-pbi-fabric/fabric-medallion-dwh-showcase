# 07_orchestration - Run the full load on schedule

One job: Run one Fabric pipeline on a schedule: land files, load bronze and silver, run gold checks, refresh the model, and send a pass or fail alert.

## Inputs
- `PLAN.md` for the Step 7/8 scope and section 7 decisions.
- `REFERENCES.md` for Fabric item IDs and the source repository.
- `sql/03_bronze/`, `sql/04_silver/`, and `sql/05_gold/` for load and check scripts.
- `scripts/06_semantic/` and `fabric/sm_dwh_sales.SemanticModel/` for the model.
- `scripts/06_report/` and `fabric/rpt_sales_review.Report/` for the report that uses the model.
- `fabric/pipelines/` for existing pipeline definitions.

Do NOT load: prior run proofs or unrelated stage references unless needed to resolve a specific question.

## Process
1. If an input is missing, stop and say which.
2. Design the pipeline activities and dependencies: to design. Use the config table and a loop to land source files, then run the full loads.
3. Run bronze checks as warnings; run silver and gold checks as blocking checks. Record results in the audit table. Failure handling: to design.
4. Refresh the semantic model after gold checks pass. Refresh activity and dependencies: to design.
5. Send a pass or fail alert and schedule the pipeline. Alert method, recipients, and schedule: to design.
6. Export the pipeline definition and capture run proof. Proof format and folder name: to design.

The course uses full reloads; incremental loads are deferred to Phase 2.

## Outputs
- Pipeline definition in `fabric/pipelines/` (file name to design, to create).
- Run proof in `docs/proofs/` (folder name to design, to create).

## Check
Run the pipeline and capture a job instance showing Succeeded; force a failure and capture the failure alert.
