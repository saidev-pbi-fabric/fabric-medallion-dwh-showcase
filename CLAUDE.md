# fabric-medallion-dwh: project rules

Personal learning project. Not employer work: no Jira, no employer names in any file or commit.

- State: THREADS.md and resume-cards/. Say "continue".
- Plan and decisions: PLAN.md (section 7 holds the locked decisions, quoted and dated).
- Links and Fabric item IDs: REFERENCES.md.
- Git: main (stable, per phase), dev (finished steps), feature/<NN-step> per step, PR into dev. Commit author must be the GitHub noreply email (set in this repo's git config).
- Diagrams: Archify skill (since 2026-12-02, replaces Excalidraw), in docs/diagrams/: `<name>.archify.json` is the source, then the HTML page, SVG and PNG exports. Not Mermaid.
- Quiz: one question per turn, Fabric or general data engineering, not course file names.
- Lessons for our own skills: docs/skill-lessons.md (build at the end of Phase 1).
- Session names (Saidev, 2026-12-02): every chat for this project ends its name with the date, for example "DWH fix 3 profile findings 2026-12-02". Name a new session this way when you start it. At close, rename the session so the date is the last part of the name. This rule is for this project only.
- Real project practice (Saidev, 2026-12-07): build and review as a real project would. Where the course simplifies, say so in the brief and the handoff. Every Codex brief carries this line.
- Codex command (Saidev, 2026-12-11): run Codex with `codex exec -s workspace-write "<prompt>"` from the project folder. `--full-auto` is not valid. A review runs read-only. Codex's own self-review is not enough: run an independent review before commit.
- Notion rules (Saidev, 2026-12-10): the repo is the source and Notion is a short summary. One page per step under the project page (REFERENCES.md). Each page has what I built, why, proof, known limits and repo links. No employer names, no secrets, no long code. Fetch the page before editing it. Edit with small replacements, never replace the whole page. Use the notion-knowledge-capture skill from the Notion plugin. Read the page back after each change.
