# Parked: generic template package (Kurt Buhler's MacGuyver toolbox)

Parked by Saidev, 2026-12-15: "seems complicated ... to be looked at and done after the others are done". Pick up only after steps 0 to 6 of the Power BI skill pack plan (ROADMAP.md) are done.

## Agreed flow (Saidev yes, 2026-12-15)
1. A script downloads https://github.com/data-goblin/powerbi-macguyver-toolbox to the machine. The package never holds copies of the templates.
2. A script converts the templates from the 2023 layout (one `report.json` per report) to PBIR (one file per visual), so agents can read each visual.
3. A list gives each template its name, use and picture link (the repo has 94 PNG pictures).
4. At design time, an HTML page shows pictures of matching templates. Saidev picks one.
5. Build time: Codex copies the picked visual file and changes only the fields.
6. Package it as a generic skill for GitHub (Saidev, 2026-12-15: "packaged into github and made generic").

Done when: all 57 templates convert and open without errors; each has a picture and a use line; one test visual is copied into a test report.

## Facts [live 2026-12-15]
- Repo tree: 1,576 paths, 57 `report.json` reports, 0 `visual.json` files, 94 PNG files. Folders: bar-charts (20+), kpi-cards (20), line-charts (16), plus ai, tabular-editor-scripts, task-flows.
- Each template ships `pbip-format` and `pbix-format`. The pbip uses the old single-file report layout and a `model.bim` model.
- Kurt's report CLI skill has a conversion guide (`pbir-cli/references/converting-reports.md`). Not tested.

## License (read 2026-12-15, "Custom Non-Commercial License")
- Allowed: personal use and study, non-commercial research, non-commercial open source.
- Not allowed without Kurt's written permission: commercial use, including paid work and use by for-profit organisations in their operations, and commercial use of derivative works.
- Conditions: keep his notice and license in copies; derivatives keep the same terms; attribute the author.
- Effect: fine for this personal learning project. Not for employer or client work without permission. Not legal advice.

## Open questions for pick-up
1. Check the license of Kurt's Claude skills (the power-bi-agentic-development plugin) as well.
2. Which converter works: Kurt's pbir CLI, Power BI Desktop save-as, or a script.
3. Whether to ask Kurt for permission for work use.

## Update 2026-12-15 (pilot)
- Open question 1 answered: Kurt's skills repo is GPL-3.0 (GitHub license API, LICENSE text). Commercial use is allowed under GPL terms with source sharing. The template toolbox keeps its non-commercial license.
- Start with a catalog that links to templates without copying them. When a build needs a template, Codex rebuilds it in our own files. Pilot of 3 templates passed: `reference/template-pilot/`. Plan and forecast: `PLAN-template-catalog.md`.
