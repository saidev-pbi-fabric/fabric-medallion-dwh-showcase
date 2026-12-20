# ID and local path classification

Counts are matching occurrences, including repeats. A file can appear in multiple categories.
GUID matches use the hyphenated shape. Local path matches cover user directories and OneDrive. Review OneDrive references for false positives.
These preliminary classifications use file names and nearby text. UNCONFIRMED classifications require review before changes.
Repository-relative file names identify locations. Examples contain shapes only.
Unreadable or missing matching files: 0. Excluded matching skill or session files: 0.
Binary files and agent skill files were excluded under the brief and global rules.

| File | Category | Count | Action | Pattern shape |
| --- | --- | ---: | --- | --- |
| `PLAN.md` | b: operational | 1 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `README.md` | b: operational | 1 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `REFERENCES.md` | b: operational | 7 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `apps/bundle-explorer-fabric/README.md` | c: example or test | 1 | KEEP | &lt;GUID&gt; |
| `apps/bundle-explorer-fabric/rayfin/.project.json` | b: operational | 1 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/app/brief-fix.md` | d: local path | 1 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `docs/proofs/07_orchestration/README.md` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/fabric-decisions/sql-readback-run1.txt` | b: operational | 3 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/01_page-frame/pbi/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/01b_title-line/PIPELINE.md` | b: operational | 1 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/01b_title-line/pbi/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/01b_title-line/publish.log` | b: operational | 3 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B1_top-area/pbi/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B1_top-area/publish_manual.log` | b: operational | 3 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B2_cards-and-charts/PIPELINE.md` | b: operational | 1 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B2_cards-and-charts/pbi/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B2_cards-and-charts/publish.log` | b: operational | 3 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B3_polish/PIPELINE.md` | b: operational | 1 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B3_polish/pbi/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B3_polish/publish.log` | b: operational | 3 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B4_layout-cards/PIPELINE.md` | b: operational | 1 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B4_layout-cards/pbi/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B4_layout-cards/publish.log` | b: operational | 3 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B5_sparklines/PIPELINE.md` | b: operational | 1 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B5_sparklines/pbi/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B5_sparklines/publish.log` | b: operational | 3 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B6_polish2/PIPELINE.md` | b: operational | 1 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B6_polish2/pbi/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B6_polish2/publish.log` | b: operational | 3 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B7_label-contrast/PIPELINE.md` | b: operational | 1 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B7_label-contrast/pbi/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B7_label-contrast/publish.log` | b: operational | 3 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B8_v2-summary/pbi/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B8_v2-summary/pbi2/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B8_v2-summary/publish.log` | b: operational | 3 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B8b_v2-summary-fix/pbi/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B8c_v2-summary-fix2/pbi/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B8c_v2-summary-fix2/publish.log` | b: operational | 3 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/B9_v2-growth/pbi/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/pipeline_01b.out` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/pipeline_01b_fix1.out` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/pipeline_01b_fix2.out` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/pipeline_B2.out` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/pipeline_B3.out` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/pipeline_B4.out` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/pipeline_B4_fix1.out` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/pipeline_B4_fix2.out` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/pipeline_B5.out` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/pipeline_B5_fix1.out` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/pipeline_B6.out` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/pipeline_B7.out` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/pipeline_B7_fix1.out` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/layers/pipeline_B7_fix2.out` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/phaseB/A/australia.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/phaseB/A/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/phaseB/A/year2012.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/phaseB/A2/australia.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/phaseB/A2/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/phaseB/A2/year2012.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/phaseB/C/australia.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/phaseB/C/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/phaseB/C/year2012.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/phaseB/C2/australia.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/phaseB/C2/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/phaseB/C2/year2012.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/phaseB/F/australia.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/phaseB/F/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/phaseB/F/year2012.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/phaseB/P4/customer_AW00012132.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/phaseB/P4/customer_AW00012301.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/polish1/pbi/growth/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/proofs/polish1/pbi/summary/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/report-build/00_MASTER_HANDOFF.md` | d: local path | 2 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `docs/report-build/33_html_v2_brief.md` | d: local path | 1 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `docs/report-build/43_validation_runner_brief.md` | d: local path | 1 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `docs/report-build/card_spike/rpt_card_spike.Report/.platform` | a: internal | 1 | KEEP | &lt;GUID&gt; |
| `docs/report-build/card_spike/rpt_card_spike.Report/definition.pbir` | b: operational | 1 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/report-build/card_spike2/pbi/default.json` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/report-build/card_spike2/publish.log` | b: operational | 3 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/report-build/card_spike2/rpt_card_spike2.Report/.platform` | a: internal | 1 | KEEP | &lt;GUID&gt; |
| `docs/report-build/card_spike2/rpt_card_spike2.Report/definition.pbir` | b: operational | 1 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/report-build/card_spike2/rpt_card_spike2.Report/definition/pages/summary/visuals/spike-d/visual.json` | a: internal | 3 | KEEP | &lt;GUID&gt; |
| `docs/report-build/card_spike2/rpt_card_spike2.Report/definition/pages/summary/visuals/spike-e/visual.json` | a: internal | 3 | KEEP | &lt;GUID&gt; |
| `docs/report-build/card_spike2/spike-d/visual.json` | b: operational | 3 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `docs/report-build/contract/report_spec.json` | c: example or test | 1 | KEEP | &lt;GUID&gt; |
| `docs/report-build/layers/B3_polish/HANDOFF.md` | d: local path | 1 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `docs/report-build/layers/B5_sparklines/HANDOFF.md` | d: local path | 1 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `docs/report-build/layers/B8_v2-summary/HANDOFF.md` | d: local path | 1 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `docs/report-build/layers/B8c_v2-summary-fix2/HANDOFF.md` | d: local path | 9 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `docs/report-build/starter/rpt_test.Report/.platform` | a: internal | 1 | KEEP | &lt;GUID&gt; |
| `docs/report-build/starter/rpt_test.Report/definition.pbir` | c: example or test | 1 | KEEP | &lt;GUID&gt; |
| `fabric/pipelines/pl_dwh_full_load.pipeline-content.json` | b: operational | 26 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `fabric/rpt_dwh_sales.Report/definition.pbir` | b: operational | 1 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `fabric/rpt_sales_review.Report/.platform` | a: internal | 1 | KEEP | &lt;GUID&gt; |
| `fabric/rpt_sales_review.Report/definition.pbir` | b: operational | 1 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `fabric/rpt_sales_review.Report/definition/pages/growth/visuals/growth-category/visual.json` | a: internal | 3 | KEEP | &lt;GUID&gt; |
| `fabric/rpt_sales_review.Report/definition/pages/growth/visuals/growth-change/visual.json` | a: internal | 3 | KEEP | &lt;GUID&gt; |
| `fabric/rpt_sales_review.Report/definition/pages/growth/visuals/growth-country-card/visual.json` | a: internal | 3 | KEEP | &lt;GUID&gt; |
| `fabric/rpt_sales_review.Report/definition/pages/growth/visuals/growth-products/visual.json` | a: internal | 3 | KEEP | &lt;GUID&gt; |
| `fabric/rpt_sales_review.Report/definition/pages/summary/visuals/summary-buyers/visual.json` | a: internal | 3 | KEEP | &lt;GUID&gt; |
| `fabric/rpt_sales_review.Report/definition/pages/summary/visuals/summary-order-value/visual.json` | a: internal | 3 | KEEP | &lt;GUID&gt; |
| `fabric/rpt_sales_review.Report/definition/pages/summary/visuals/summary-orders/visual.json` | a: internal | 3 | KEEP | &lt;GUID&gt; |
| `fabric/rpt_sales_review.Report/definition/pages/summary/visuals/summary-sales/visual.json` | a: internal | 3 | KEEP | &lt;GUID&gt; |
| `fabric/sm_dwh_sales.SemanticModel/.platform` | a: internal | 1 | KEEP | &lt;GUID&gt; |
| `fabric/sm_dwh_sales.SemanticModel/definition/expressions.tmdl` | a: internal | 3 | KEEP | &lt;GUID&gt; |
| `fabric/sm_dwh_sales.SemanticModel/definition/relationships.tmdl` | a: internal | 3 | KEEP | &lt;GUID&gt; |
| `fabric/sm_dwh_sales.SemanticModel/definition/tables/Age Band.tmdl` | a: internal | 5 | KEEP | &lt;GUID&gt; |
| `fabric/sm_dwh_sales.SemanticModel/definition/tables/Basket Type.tmdl` | a: internal | 5 | KEEP | &lt;GUID&gt; |
| `fabric/sm_dwh_sales.SemanticModel/definition/tables/Customer.tmdl` | a: internal | 11 | KEEP | &lt;GUID&gt; |
| `fabric/sm_dwh_sales.SemanticModel/definition/tables/Date.tmdl` | a: internal | 15 | KEEP | &lt;GUID&gt; |
| `fabric/sm_dwh_sales.SemanticModel/definition/tables/Product.tmdl` | a: internal | 16 | KEEP | &lt;GUID&gt; |
| `fabric/sm_dwh_sales.SemanticModel/definition/tables/Sales.tmdl` | a: internal | 10 | KEEP | &lt;GUID&gt; |
| `resume-cards/dwh-fabric-medallion.md` | d: local path | 6 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `scripts/06_report/02_check_mockup_numbers_readonly.py` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/06_report/03_fill_mockup_placeholders_WRITE.py` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/06_report/04_build_report_spec_readonly.py` | b: operational | 1 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/06_report/11_capture_report_states_readonly.js` | d: local path | 1 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `scripts/06_report/12_score_arms_readonly.py` | d: local path | 2 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `scripts/06_report/15_test_check_layer_readonly.py` | d: local path | 2 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `scripts/06_report/17_run_layer_pipeline_WRITE.py` | b: operational | 1 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/06_report/17_run_layer_pipeline_WRITE.py` | d: local path | 1 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `scripts/06_report/43_capture_small_window_readonly.js` | d: local path | 1 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `scripts/06_report/44_make_lab_report_WRITE.py` | d: local path | 1 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `scripts/06_report/45_clip_check_readonly.js` | d: local path | 1 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `scripts/06_report/47_apply_manual_and_navigator_WRITE.py` | d: local path | 1 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `scripts/06_report/48_read_rendered_states_readonly.js` | d: local path | 1 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `scripts/06_report/51_cleanup_and_move_report_WRITE.py` | b: operational | 4 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/06_report/52_create_reporting_folder_WRITE.py` | b: operational | 3 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/06_semantic/01_create_semantic_model_WRITE.sh` | b: operational | 3 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/06_semantic/02_get_model_definition_readonly.sh` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/06_semantic/03_update_model_definition_WRITE.sh` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/07_orchestration/02_screenshot_pipeline_readonly.js` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/07_orchestration/02_screenshot_pipeline_readonly.js` | d: local path | 1 | REPLACE with relative path or &lt;local path&gt; | &lt;local path&gt; |
| `scripts/07_orchestration/04_add_refresh_step_WRITE_local.py` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/07_orchestration/07_show_pipeline_steps_readonly.py` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/07_orchestration/08_show_run_steps_readonly.py` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/07_orchestration/09_dump_alert_steps_readonly.py` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/07_orchestration/10_fix_alert_steps_WRITE.py` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/07_orchestration/11_force_failure_test_WRITE.py` | c: example or test | 2 | KEEP | &lt;GUID&gt; |
| `scripts/07_orchestration/12_create_daily_schedule_WRITE.py` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/07_orchestration/13_export_pipeline_readonly.py` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/07_orchestration/16_set_alert_text_WRITE.py` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/07_orchestration/17_show_alert_input_readonly.py` | b: operational | 1 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/08_tests/01_readiness_readonly.py` | c: example or test | 1 | KEEP | &lt;GUID&gt; |
| `scripts/08_tests/02_model_readiness_readonly.py` | c: example or test | 1 | KEEP | &lt;GUID&gt; |
| `scripts/09_app/01_app_data_checks_readonly.py` | b: operational | 1 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `scripts/validate/specs/sales_review.spec.json` | c: example or test | 1 | KEEP | &lt;GUID&gt; |
| `sql/03_bronze/04_load_bronze.sql` | b: operational | 2 | REPLACE with placeholder; UNCONFIRMED, review context | &lt;GUID&gt; |
| `tests/06_semantic/test_measures_readonly.py` | c: example or test | 2 | KEEP | &lt;GUID&gt; |

## Totals

- a: 103 occurrences.
- b: 226 occurrences.
- c: 10 occurrences.
- d: 35 occurrences.

## Local-only clutter candidates

- `docs/proofs/layers/01b_title-line/publish.log`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/B1_top-area/publish_manual.log`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/B2_cards-and-charts/publish.log`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/B3_polish/publish.log`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/B4_layout-cards/publish.log`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/B5_sparklines/publish.log`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/B6_polish2/publish.log`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/B7_label-contrast/publish.log`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/B8_v2-summary/publish.log`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/B8c_v2-summary-fix2/publish.log`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/pipeline_01b.out`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/pipeline_01b_fix1.out`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/pipeline_01b_fix2.out`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/pipeline_B2.out`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/pipeline_B3.out`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/pipeline_B4.out`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/pipeline_B4_fix1.out`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/pipeline_B4_fix2.out`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/pipeline_B5.out`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/pipeline_B5_fix1.out`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/pipeline_B6.out`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/pipeline_B7.out`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/pipeline_B7_fix1.out`: Run output records build activity. Confirm retained evidence before moving.
- `docs/proofs/layers/pipeline_B7_fix2.out`: Run output records build activity. Confirm retained evidence before moving.
- `docs/report-build/card_spike2/publish.log`: Run output records build activity. Confirm retained evidence before moving.

Old plan candidates are UNCONFIRMED until their current use is checked.
