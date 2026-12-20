# Power BI design review gap read

Date 2026-12-15

## Sources and method

The requirements come from `docs/report-build/reference/parked_skill_powerbi-design-review.md` (17 lines) and the original-prompt additions supplied in the brief.

The skill paths below are relative to `~/.claude/plugins/cache/power-bi-agentic-development/reports/26.40.9/skills/`. Line counts include blank lines. Evidence uses one-based source line numbers. The assessment covers both skill files and every file in their `references/` folders.

| Source file | Lines |
| --- | ---: |
| `review-report/SKILL.md` | 281 |
| `review-report/references/accessibility-audit.md` | 104 |
| `review-report/references/best-practices.md` | 167 |
| `review-report/references/distribution.md` | 258 |
| `review-report/references/export-to-excel.md` | 117 |
| `review-report/references/performance-audit.md` | 110 |
| `review-report/references/performance.md` | 158 |
| `review-report/references/report-metadata.md` | 150 |
| `review-report/references/usage-interpretation.md` | 100 |
| `review-report/references/usage-metrics.md` | 449 |
| `pbi-report-design/SKILL.md` | 350 |
| `pbi-report-design/references/anti-patterns.md` | 67 |
| `pbi-report-design/references/cards-and-kpis.md` | 265 |
| `pbi-report-design/references/chart-selection.md` | 98 |
| `pbi-report-design/references/custom-visuals.md` | 38 |
| `pbi-report-design/references/design-identity.md` | 88 |
| `pbi-report-design/references/filter-pane.md` | 38 |
| `pbi-report-design/references/layout-guidelines.md` | 280 |
| `pbi-report-design/references/mobile.md` | 43 |
| `pbi-report-design/references/page-shapes.md` | 89 |
| `pbi-report-design/references/page-titles.md` | 200 |
| `pbi-report-design/references/quality-gate.md` | 59 |
| `pbi-report-design/references/tables-and-matrices.md` | 239 |
| `pbi-report-design/references/tooltips-and-annotations.md` | 73 |
| `pbi-report-design/references/visual-colors.md` | 201 |

COVERED means the two skills supply the requested practice or format. PARTLY means they supply a check, example or related workflow that needs adaptation. GAP means the requested capability or deliverable is absent. Related plugins and scripts were considered only where the supplied text mentions them. The six research sites are requirements for the future skill. This comparison checks whether the supplied files address them.

## Requirements and coverage

| # | Requirement | Verdict | Evidence (file:line + short quote) | What is missing |
| ---: | --- | --- | --- | --- |
| 1 | Provide a reusable skill focused on Power BI design review. | PARTLY | `review-report/SKILL.md:77` "Evaluate the visual design and information architecture." | Define a standalone design review entry point with a narrow scope. The review skill also covers usage, performance and governance. |
| 2 | Complement the existing build and validation workflow. | COVERED | `pbi-report-design/SKILL.md:273` "it runs against the finished artifact and decides whether it ships." |  |
| 3 | Review reports read-only by default and forbid modifying them during review. | PARTLY | `review-report/references/accessibility-audit.md:7` "A pure-geometry audit from the PBIR position blocks" | Set a read-only rule for the entire review. The audit also includes a write command at line 15. |
| 4 | Research the named references where reachable. | GAP |  | Consult data-to-viz.com, colorbrewer2.org, dashboarddesignpatterns.github.io, storytellingwithdata.com, dataviz-inspiration.com and the Tabular Editor blog. |
| 5 | Use design references as guidance that depends on context. | COVERED | `review-report/references/best-practices.md:9` "Best practices are defaults, not mandates." |  |
| 6 | Accept a PBIP project as an input. | PARTLY | `pbi-report-design/SKILL.md:330` "PBIP project structure, table/measure renames, project forking" | Define how a `.pbip` entry point resolves to report and model folders. |
| 7 | Accept PBIR report definitions as input. | COVERED | `review-report/references/accessibility-audit.md:42` "The following checks produce findings from `visual.json` alone:" |  |
| 8 | Accept TMDL when the review requires model context. | PARTLY | `review-report/references/best-practices.md:19` "Read the report definition and the definition of its underlying semantic model" | Define when to read supplied `.tmdl` files and what can be checked if the model is unavailable. |
| 9 | Accept screenshots as review evidence. | COVERED | `review-report/references/best-practices.md:13` "When viewing a report (via Chrome MCP, Playwright, devtools, or screenshot)" |  |
| 10 | Use supplied business requirements to assess the design. | COVERED | `review-report/SKILL.md:12` "based on accurately gathered requirements." |  |
| 11 | Use the intended audience to assess the design. | COVERED | `review-report/references/best-practices.md:21` "What are they expected to do with this data? Ask the user." |  |
| 12 | Avoid assuming business requirements when evidence is missing. | COVERED | `review-report/references/best-practices.md:25` "don't assume purpose from the visual layout or metadata alone." |  |
| 13 | Say which checks are scriptable and which need visual inspection or business context. | PARTLY | `review-report/references/accessibility-audit.md:3` "File-level checks that can be run from the terminal" | Map checks across all five categories to static, rendered or live, and business evidence. |
| 14 | Only claim visual verification after inspecting a render. | COVERED | `pbi-report-design/references/quality-gate.md:9` "A gate passed on JSON alone is provisional until the screenshots agree." |  |
| 15 | A. Review visual selection. | COVERED | `review-report/references/best-practices.md:48` "Match the visualization type to the analytical question being asked." |  |
| 16 | B. Review layout and hierarchy. | COVERED | `review-report/references/best-practices.md:39` "Most important and simplest information in the top-left; more detailed/dense information in the bottom-right" |  |
| 17 | C. Review colour and accessibility. | COVERED | `pbi-report-design/references/quality-gate.md:46` "status and sentiment pair with an icon, shape, or label" |  |
| 18 | D. Review data storytelling. | COVERED | `pbi-report-design/references/tooltips-and-annotations.md:60` "Review checklist: flag weak narrative" |  |
| 19 | E. Review navigation and usability. | COVERED | `review-report/references/performance-audit.md:97` "Navigation integrity"<br>`review-report/references/best-practices.md:129` "Try to interact with the report to verify cross-filtering works as expected" |  |
| 20 | Check consistency across report pages and visuals. | COVERED | `review-report/references/best-practices.md:85` "Formatting should be functional and consistent between visuals, pages, and related reports." |  |
| 21 | Prioritise actionable findings. | COVERED | `review-report/SKILL.md:8` "The output is a prioritized list of findings with concrete recommendations." |  |
| 22 | Give each finding a category. | COVERED | `review-report/SKILL.md:240` "[Design] No page titles on 2 of 3 pages" |  |
| 23 | Assign Critical, Major or Minor severity to each finding. | PARTLY | `pbi-report-design/references/quality-gate.md:55` "severity: critical \| warning \| suggestion" | Define Critical, Major and Minor for design findings and apply them consistently. |
| 24 | State the issue in each finding. | COVERED | `pbi-report-design/references/quality-gate.md:53` "issue:    <what is wrong>" |  |
| 25 | Give evidence for each finding. | PARTLY | `review-report/SKILL.md:244` "[Design] Inconsistent margins (24px left, 32px right)" | Require an evidence field that identifies the source and the observation for every finding. |
| 26 | Explain why each finding matters. | PARTLY | `review-report/references/performance-audit.md:110` "Stale references resolve empty at runtime without a validation error." | Require a short consequence for the audience, task or decision in every finding. |
| 27 | Provide a fix for each finding. | COVERED | `pbi-report-design/SKILL.md:269` "Recommended fixes with commands or patterns" |  |
| 28 | Distinguish verified findings, items to inspect visually and business questions. | PARTLY | `review-report/references/accessibility-audit.md:3` "Keep the two sets separate" | Define the three output groups and add a place for unresolved business questions. |
| 29 | Support a pre-development design review. | PARTLY | `pbi-report-design/SKILL.md:19` "Before any layout work, lock the report's identity" | Define what can be reviewed before PBIR exists using requirements, audience, sketches or wireframes. |
| 30 | Support a review during development. | COVERED | `review-report/SKILL.md:200` "Design, data model binding, performance, accessibility, structure" |  |
| 31 | Support a review before deployment. | COVERED | `review-report/SKILL.md:22` "Reviewing report quality before a release or handoff" |  |
| 32 | Open the review with an overall assessment. | PARTLY | `review-report/SKILL.md:223` "Present findings as a structured summary." | Add a design assessment that reflects the scope, stage and strength of the evidence. |
| 33 | Use Critical, Major and Minor as output sections. | PARTLY | `review-report/SKILL.md:236` "CRITICAL" | Replace the Critical/High/Medium/Low report headings with the required three sections. |
| 34 | Include an items-needing-manual-verification section. | PARTLY | `review-report/references/accessibility-audit.md:99` "These cannot be confirmed from files" | Add a report section that states what to verify and the required evidence or interaction. |
| 35 | Close with recommended next actions. | PARTLY | `pbi-report-design/SKILL.md:269` "Recommended fixes with commands or patterns" | Add a prioritised next-actions section that reflects the review stage. |
| 36 | Locate findings by file path, page name and visual ID where applicable. | PARTLY | `pbi-report-design/references/quality-gate.md:54` "location: <page / visual>" | Require the artifact path, page display name and actual PBIR visual ID where available. |
| 37 | Use the standard skill structure. | COVERED | `pbi-report-design/SKILL.md:2` "name: pbi-report-design"<br>`pbi-report-design/SKILL.md:308` "References" |  |
| 38 | Place detail in reference files for progressive disclosure. | COVERED | `pbi-report-design/SKILL.md:202` "For chart-type selection" |  |
| 39 | Require no extra dependencies. | GAP |  | Specify a core file-reading workflow that works without a new CLI, package, tenant login or rendering tool. |
| 40 | Inspect existing skills before building and protect them from overwrite. | GAP |  | Check for overlap and name collisions, then create the new skill in its own folder. |
| 41 | Deliver the skill files and explain their folder structure. | PARTLY | `pbi-report-design/SKILL.md:313` "The design gate: closing checks" | Supply the new files and a short map explaining where each part of the review lives. |
| 42 | Provide example commands. | PARTLY | `review-report/references/accessibility-audit.md:10` "pbir visuals properties "Sales.Report/Overview.Page/*" -s position --json" | Show how to invoke the design review and run representative read-only checks with existing tools. |
| 43 | Provide a demo review of a PBIP/PBIR project. | GAP |  | Run the full review format against a real or labelled sample PBIP/PBIR project with traceable evidence. |
| 44 | Document review limits and the inputs that improve confidence. | PARTLY | `pbi-report-design/references/quality-gate.md:9` "A gate passed on JSON alone is provisional until the screenshots agree." | State what each input can establish and name the additional artifacts or context that would improve confidence. |
| 45 | Document how the review could later fit into CI/CD. | GAP |  | Describe where to run the read-only checks, how to publish findings and how to handle manual approval. |

## Summary and build list for step 3

**45 requirements. 22 COVERED, 18 PARTLY, 5 GAP.**

An extension to `review-report` would share its lifecycle and reporting flow. A thin companion skill can reuse the same design references while giving local design reviews their own read-only intake and findings template. The companion needs the following additions.

- Skill scope and packaging. Create a dedicated `SKILL.md` with references, document the folder, check for collisions and keep the review read-only with a file-only baseline. (Rows 1, 3, 39, 40, 41.)
- Research. Record which of the six requested sources were reachable and which principles apply to the report's audience and task. (Rows 4.)
- Inputs and verification. Define PBIP and TMDL intake, map each check to its evidence needs, and show which extra inputs resolve an uncertainty. Keep verified findings, manual checks and business questions distinct. (Rows 6, 8, 13, 28, 44.)
- Pre-development. Add a path for requirements and design artifacts before report files exist. Reuse the existing development checks and closing gate for the other stages. (Rows 29.)
- Review template. Define the severity rubric, require evidence and impact per finding, and specify all headings and location fields, including what to record when no visual ID exists yet. (Rows 23, 25, 26, 32, 33, 34, 35, 36.)
- Examples and CI/CD. Add review invocations and read-only examples, produce a traceable project demo, and document how CI/CD could run static checks and surface the manual approval step. (Rows 42, 43, 45.)

## Reuse and project notes

- Reuse the five closing checks in `pbi-report-design/references/quality-gate.md:11` for design identity, page intent, spacing, evidence-backed callouts and accessibility. A JSON-only pass is provisional. Check the actual render and confirm quantitative callouts against the model when access permits. Apply the new severity rubric to the observed impact.
- Reuse the repair patterns in `pbi-report-design/references/anti-patterns.md:9` for gauges, card walls, raw field names, inline hex and off-grid drift. Use `pbi-report-design/references/design-identity.md:3` and `pbi-report-design/references/page-shapes.md:9` when a theme or page intent is documented. Confirm the intended design with the team when it is unclear.
- Reuse geometry, tab order and the SVG, script visual and mobile checks in `review-report/references/accessibility-audit.md:5`. Use live keyboard and screen-reader verification for the checks at line 97, and a native-app check for phone layout at line 95. Treat the `pbir set` instruction at line 15 as a proposed repair in the review.
- Reuse the interaction and navigation audit in `review-report/references/performance-audit.md:76`. Resolve actual page and bookmark names, account for cross-report drillthrough, and verify important filter and navigation paths live with representative users or test roles.
- The equal-gap rule in `pbi-report-design/references/quality-gate.md:31` simplifies layout. Use the distinct intra-group, inter-group and margin tiers in `pbi-report-design/references/layout-guidelines.md:28` to judge whether a difference is intentional. The one-shape rule at `pbi-report-design/references/quality-gate.md:22` is a design heuristic. Check whether an apparent second purpose is necessary for the audience's task before assigning severity.
- Readability needs the rendered canvas at the intended size. The suggested font floors differ between `review-report/references/best-practices.md:107` and `pbi-report-design/SKILL.md:165`. Treat both as review prompts and confirm readability for the intended audience.
