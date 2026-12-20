# Sources for the front-page documents

Each row groups related claims. Run figures describe the recorded runs, not current state.

| claim | number or fact | file path you opened |
| --- | --- | --- |
| Project and app | Public bike retail sample, learning project, bundles, returns and saved SQL decisions | `apps/bundle-explorer-fabric/README.md` |
| Warehouse and course | Fabric Warehouse, bronze, silver, gold, course changes and added checks | `docs/requirements.md` |
| Bronze result | Six source tables, including 60,398 sales rows | `docs/proofs/wo-02-first-run/README.md` |
| Silver result | 60,398 sales rows; zero of 37 stop checks failed | `docs/proofs/silver-first-run/README.md` |
| Gold result | 60,398 sales rows, 18,485 customer rows, 296 product rows | `docs/proofs/gold-first-run/README.md` |
| Report | Semantic model and two report pages | `docs/semantic/model-docs/model-overview.md`; `fabric/rpt_sales_review.Report/definition/pages/pages.json`; `docs/report-build/36_report_build_flow.md` |
| Pipeline | Loads, checks, model refresh, daily schedule and failure alerts | `docs/proofs/07_orchestration/README.md` |
| Pipeline limitation | Failed activity can coexist with overall Completed status after alerts | `docs/proofs/07_orchestration/README.md` |
| Architecture links | Build and app architecture pictures exist | `docs/diagrams/architecture.png`; `docs/diagrams/bundle-explorer-architecture.png` |
| Build process | Claude and Codex shared building and review | `docs/process/how-we-used-claude-and-codex.md` |
| Repository map | Workflow, learning, application, documentation and experience files | `.github/pull_request_template.md`; `08_learnings/2026-12-13.md`; `apps/bundle-explorer/README.md`; `apps/bundle-explorer-fabric/README.md`; `docs/execution-plan.md`; `resume-cards/dwh-fabric-medallion.md` |
| Repository map | Fabric definitions, scripts, SQL and semantic model tests | `fabric/pipelines/pl_dwh_full_load.README.md`; `fabric/rpt_sales_review.Report/definition/pages/pages.json`; `fabric/sm_dwh_sales.SemanticModel/definition/database.tmdl`; `scripts/01_profile_sources_readonly.py`; `sql/03_bronze/01_create_load_config.sql`; `tests/06_semantic/test_measures_readonly.py` |
| Data history | Full reloads; incremental loads and history deferred | `docs/requirements.md` |
| Setup accounts and resources | Fabric workspace, Lakehouse, Warehouse, schemas and subsequent Fabric items | `docs/execution-plan.md`; `docs/proofs/08_tests/00_readiness.md`; `apps/bundle-explorer-fabric/README.md` |
| Setup configuration | Example provides workspace and semantic model placeholders | `config.example.json` |
| Setup limitations | Complete stranger permissions, capacity and deployment instructions are unconfirmed | `docs/execution-plan.md`; `fabric/pipelines/pl_dwh_full_load.README.md`; `apps/bundle-explorer-fabric/README.md` |
| Setup sequence | Bronze configuration and pipeline instructions | `docs/execution-plan.md`; `fabric/pipelines/pl_dwh_full_load.README.md` |
| Setup sequence | Silver and gold tables, load and check order | `docs/proofs/silver-first-run/README.md`; `docs/proofs/gold-first-run/README.md` |
| Setup sequence | Pipeline refresh, schedule and failure alert setup | `docs/proofs/07_orchestration/README.md` |
| Setup sequence | Model, report and app materials | `docs/semantic/model-docs/index.md`; `docs/report-build/36_report_build_flow.md`; `apps/bundle-explorer-fabric/README.md` |
| Fabric app commands | npm install, dev, typecheck, test, build, lint and rayfin:up; supported Node.js versions | `apps/bundle-explorer-fabric/README.md` |
| Offline app commands | npm ci, test, build and dev | `apps/bundle-explorer/README.md` |
| Model security | No row-level security; public course data and one user | `docs/semantic/model-docs/security-and-extensions.md` |
| App authentication | Protected content requires sign-in | `apps/bundle-explorer-fabric/README.md` |
| Decision persistence | Signed-in saves read back from SQL | `docs/proofs/fabric-decisions/README.md` |
| Demo roles | Category Manager, Sales Lead and Analyst roles are selected on screen | `apps/bundle-explorer-fabric/README.md`; `docs/proofs/fabric-decisions/README.md` |
| Decision enforcement | Forged owner and disallowed role actions refused; valid control accepted | `docs/proofs/fabric-decisions/negative-tests-final.txt` |
| Decision history | Append-only; update and delete unavailable; corrections use comments | `apps/bundle-explorer-fabric/README.md`; `docs/proofs/fabric-decisions/negative-tests-final.txt` |
| Security test limitation | Only one signed-in identity was available | `docs/proofs/fabric-decisions/README.md` |
