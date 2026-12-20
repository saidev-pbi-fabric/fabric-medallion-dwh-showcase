# Brief W3a: complete the gold data dictionary (Codex Terra)

Folder: this repo, branch feature/11-process-pages. You edit only docs/semantic/model-docs/data-dictionary.md and write docs/portfolio/dictionary-sources.md. You do not commit, sign in or touch other files. Deadline: 15 minutes.

Skill list (own skills, plugins, project skills):
- SKIP all agent-skills and plugins: Codex cannot load them.
- USE no skill: reading SQL and writing a table.

Test count: not applicable, prose only. No click check applies.

Rules (real project practice): build and review as a real project would. Plain words, no em dashes, no employer names, no ids, no local paths.
Task: the rubric item C3 asks for a data dictionary or contract for every gold table. Read sql/05_gold (the create scripts and check scripts), docs/gold/gold_design.md and the current data-dictionary.md. For each gold table list: purpose, grain (one row is one what), primary key, foreign keys, and every column with type, meaning and source (silver column or rule). Mark a hidden source column as hidden. Keep the existing correct text, fix what disagrees with the SQL, and add what is missing.
In docs/portfolio/dictionary-sources.md list each table with the SQL file and line range you used. If the SQL and the design note disagree, list it under "Conflicts", do not choose silently.
Answer with a count of gold tables and columns covered and the conflicts found.
