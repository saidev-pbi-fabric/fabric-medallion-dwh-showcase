# sm_dwh_sales: Documentation

Documentation for the `sm_dwh_sales` Power BI semantic model (Direct Lake on the gold layer of the Fabric warehouse).

## Contents

- [Model Overview](./model-overview.md): purpose, storage mode, scale, business domains
- [Data Dictionary](./data-dictionary.md): every table and column, with type, visibility, source column and description
- [Measures](./measures.md): all 32 measures, purpose first, then how each works, then the exact DAX
- [Relationships](./relationships.md): star schema, cardinality, cross-filter, date table, findings
- [Security and Extensions](./security-and-extensions.md): hierarchies, calculation groups, perspectives, row-level security
- [AI Readiness Review](./ai-readiness-review.md): checked against Microsoft Learn guidance for Copilot and Fabric data agents
- [Open Questions](./open-questions.md): gaps and Phase 2 items

Related: [business problem](../business_problem.md), [design decisions](../model_design.md), [Prep data for AI settings](../prep_data_for_ai.md), [measure test proof](../../proofs/semantic-model-tests/README.md).

## Source

- **Input type:** TMDL folder (`fabric/sm_dwh_sales.SemanticModel`), the repo copy of the live model.
- **Captured:** 2026-12-10. The initial model was verified live. The 2026-12-10 review changes in this repo are pending live verification.
- **Scope of this pass:** full model.
- **How it is built:** `data-dictionary.md` and `measures.md` come from `python scripts/06_semantic/build_model_docs.py`, so types, descriptions and DAX always match the model files. The other pages are written by hand. Re-run the script after every model change.

---
*Generated using the `document-powerbi-semantic-model` skill. Privacy check applied: no tenant, workspace or item ids, connection strings or private data in these pages. The data is the public course dataset.*
