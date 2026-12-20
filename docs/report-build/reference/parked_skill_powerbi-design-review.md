# Parked: skill `powerbi-design-review` (prompt kept as pasted by Saidev, 2026-12-13, shortened to its requirements)

Objective: a reusable, read-only, evidence-based design review skill for Power BI (visual choice, layout, accessibility, consistency, storytelling). Complements the existing build and validation workflow. Do not modify reports.

Research sources (read where reachable, do not treat as universal rules): data-to-viz.com, colorbrewer2.org, dashboarddesignpatterns.github.io, storytellingwithdata.com, dataviz-inspiration.com. Add the Tabular Editor blog.

Inputs it should accept: PBIP, PBIR, TMDL (when relevant), screenshots, business requirements and audience. Say what can be checked by script and what needs a visual look or business context. Never claim a visual check when only metadata was available.

Five categories: A visual selection, B layout and hierarchy, C colour and accessibility, D data storytelling, E navigation and usability.

Each finding: category, severity (Critical, Major, Minor), issue, evidence, why it matters, fix. Separate verified findings, items needing a visual look, and questions for the business.

Stages: before development, during development, before deployment. Output: overall assessment, critical, major, minor, items to verify by hand, next actions, with file paths, page names and visual ids.

Build rules: official skill structure, progressive disclosure (details in reference files), no extra dependencies, read-only by default, inspect existing skills first and never overwrite, focused not a framework.

Deliverables: the skill files, folder structure explained, example commands, a demo review of a PBIP/PBIR project, limits and better inputs, and a note on later CI/CD use.
