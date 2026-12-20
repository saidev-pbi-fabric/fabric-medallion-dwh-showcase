# Codex brief: read one blog post and save the useful facts (read-only)

Real project practice: read as a real project would; say in the handoff what you simplified.
Read-only web read. Write only: docs/notes/fabric-apps-explained-tabular-editor.md. No Fabric changes, no sign-in, no install, no download of files, no commit, no push.

## Task
Open https://tabulareditor.com/blog/fabric-apps-explained-visualization-as-code-in-a-data-app-dashboard and read the whole post. Then follow only the links inside it that are on microsoft.com, learn.microsoft.com, github.com/microsoft, or tabulareditor.com, one level deep, and note what each offers. Do not follow any other site.

## Output (docs/notes/fabric-apps-explained-tabular-editor.md)
- Five-line summary: what the post says a Fabric (Data) App is, and why "visualization as code" matters.
- Facts relevant to our project, each tagged [blog] with the section name: the project is a local D3 explorer on a semantic model snapshot with a Decisions layer (browser storage today) that we want to move to a Fabric App with a database. List: templates or starter projects named, how the data connects (semantic model, SQL, GraphQL), libraries or charting approach, deploy steps, limits, and anything that contradicts our notes (docs/notes/fabric-app-database-research.md, which is based on Microsoft Learn).
- A table-free list "Links in the post": for each link, URL, what it is, and "helps us: yes, no or maybe, because ...".
- A section "What I would reuse" (max 5 items) and "What to ignore".
- Facts must come from the page. The post is a secondary source: tag [blog], never [docs]. Summaries only, in your own words. At most one quote, under 15 words, with attribution. No em or en dashes. No absolute paths.

Skill list: USE `research` style (tagged claims, source named); SKIP all build, UI, Jira, email and LinkedIn skills.
Rules: never run bare python or node. Browser or fetch limited to the pages named above.
Done when: the file exists with every section; stdout ends with the five-line summary and the "What I would reuse" list.

## Retry note
A first run read the post but stopped before saving. This time: write the output file as soon as you have the post text (a first version within your first few steps), then improve it with the link checks and rewrite the file. Do not end your turn until the file exists. Report the file path at the end.
