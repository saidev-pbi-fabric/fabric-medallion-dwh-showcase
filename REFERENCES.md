# References

## Data With Baraa
- Course project (datasets, scripts, tests, docs): https://github.com/DataWithBaraa/sql-data-warehouse-project
- Claude Code data engineering skills: https://github.com/DataWithBaraa/claude-code-data-engineering-skills

Installed 2026-11-30 from commit c44e0bd into ~/.claude/skills with a `baraa-` prefix (avoids clashes such as `docs`):
baraa-profile, baraa-contract, baraa-metadata, baraa-test-data, baraa-pr-review, baraa-quality, baraa-incident, baraa-impact, baraa-docs, baraa-toolkit.
Not installed: big-review, cost-review, migration, knowledge-refresh, data-product, reconcile.

## Fabric
- Learning workspace: https://app.powerbi.com/groups/<WORKSPACE_ID>/list?experience=power-bi

Project items (checked live 2026-11-30):
- Folder dwh_medallion: <ITEM_ID> (subfolders 01_landing, 02_warehouse, 03_orchestration, 04_reporting (holds sm_dwh_sales and the report Sales Review, created 2026-12-13))
- Lakehouse lh_dwh_landing: <ITEM_ID> (in 01_landing)
- Warehouse wh_dwh_medallion: <ITEM_ID> (in 02_warehouse), schemas bronze, silver, gold, audit
- Pipeline pl_dwh_full_load: <ITEM_ID> (in 03_orchestration, created 2026-12-06 by Saidev; read back live: 1 activity, LookupLoadConfig)

## GitHub
- Repo: https://github.com/saidev-pbi-fabric/fabric-medallion-dwh-showcase
- Branch protection on main is not available for a private repo on the free plan. Rule by habit until the repo goes public.

## Fabric app inspiration (saved 2026-12-19, from Saidev)
- Fabric Apps gallery (community forum): https://community.fabric.microsoft.com/category/pbi_comm_galleries/discussions/pbi_fabricappsgallery
- Live example app: <fabric-app-link>
- Awesome Rayfin list (Microsoft): https://github.com/microsoft/awesome-rayfin
- Rayfin semantic directory template: https://github.com/shaneolson47/Rayfin-Semantic-Directory-Template
- Fabric Apps gallery site: https://kornalexander.github.io/Fabric-Apps/#gallery
- BI Park Fabric apps showcase (strong design reference, "Strategic investment portfolio" app): https://bipark.ai/fabric-apps/
- Research result: docs/notes/fabric-app-inspiration.md

## Notion
- Project page (private draft): <notion-page-link>
- Step pages (created 2026-12-10, children of the project page): Step 3 bronze <notion-page-link> , Step 4 silver <notion-page-link> , Step 5 gold <notion-page-link> , Step 6 semantic model and report <notion-page-link> , Step 7 orchestration <notion-page-link>

Step 6 items (created 2026-12-10, read back live):
- Semantic model sm_dwh_sales (Direct Lake): <ITEM_ID> (in folder dwh_medallion, moved 2026-12-10)
- Gold lookup tables for the model: gold.ref_age_band, gold.ref_basket_type
- Report "Sales Review" (final name, published 2026-12-13 in workspace the learning workspace): id <ITEM_ID>. Published with scripts/06_report/49_publish_final_report_WRITE.py. Moved to folder dwh_medallion on 2026-12-13. Test copies zz_test_lab and zz_test_layers were deleted the same day (Saidev: "remove the duplicate and test files").
