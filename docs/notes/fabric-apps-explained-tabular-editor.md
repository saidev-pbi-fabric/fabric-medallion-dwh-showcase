# Fabric Apps for the D3 explorer

[Tabular Editor article](https://tabulareditor.com/blog/fabric-apps-explained-visualization-as-code-in-a-data-app-dashboard) by Kurt Buhler and Ruben Van de Voorde, updated December 17, 2026. Secondary source.

## Five-line summary

[blog] Key takeaways. Fabric hosts a browser app as a workspace item.<br>
[blog] Compare Fabric Apps and data apps. The analytical starter reads a published semantic model through DAX.<br>
[blog] Compare Fabric Apps and data apps. The operational example reads and writes managed SQL through GraphQL.<br>
[blog] Key takeaways. Visualization as code lets us keep D3 and define how selections affect charts.<br>
[blog] Key considerations and caveats. We must implement and test accessibility and consistent interactions ourselves.

## Project facts

- [blog] Compare Fabric Apps and data apps. The default operational app has a child database. The Rayfin `dataapp` template provisions none.
- [blog] So, what's actually inside of a Data App? Entra SSO carries the viewer's identity to the model, where row security applies. TypeScript fills filter placeholders in DAX. The React example uses Vega-Lite JSON. D3 needs its own formatting, themes and cross-filtering.
- [blog] A Data App isn't (just) a dashboard. Fabric User Data Functions offer another writeback route.
- [blog] Create a custom interactive dashboard in a data app. The capacity walkthrough requires model Read and Build, workspace Contributor or higher, and tenant approval for Fabric Apps and semantic model query execution.
- [blog] Create a custom interactive dashboard in a data app. Scaffold `dataapp`, add `fabric-semanticmodel` with workspace and model IDs and `executeQuery`, then install the indicated packages. Validate DAX and preview locally. `rayfin up` builds, uploads assets to OneLake and creates or updates the app. Verify results with another viewer.
- [blog] Power BI Desktop for Apps (preview). The authors describe a separate SQL-backed Desktop route requiring capacity to publish. They report a 1 GB PostgreSQL limit on Pro via portal or CLI, without Rayfin functions, file storage or anonymous data access.

## Comparison with our database notes

- [blog] Compare Fabric Apps and data apps. The automatic SQL description is too broad for [our database notes](fabric-app-database-research.md), sections 1 and 2. Our Universal App plan explicitly enables Data and selects a dialect. The Pro limit agrees. Do not assume every starter provisions SQL.
- [blog] Create a custom interactive dashboard in a data app. The walkthrough demonstrates model reads only. It leaves open how to combine that connector with Decisions storage. Model row security alone gives us no evidence of write protection.

## Links in the post

[blog] Each article destination appears once. The verdicts reflect our project. Site menus, promotions and media embeds are excluded.

### Checked on the named hosts

- [Data app walkthrough](https://learn.microsoft.com/en-gb/fabric/apps/data-apps-template) helps us: yes, because it covers the DAX connector.
- [First Fabric project](https://learn.microsoft.com/en-gb/fabric/apps/create-app) helps us: yes, because it covers workspace and project setup.
- [Project structure](https://learn.microsoft.com/en-gb/fabric/apps/project-structure) helps us: yes, because it locates Data configuration and schema files.
- [App licensing](https://learn.microsoft.com/en-us/fabric/apps/licensing) helps us: yes, because workspace choice affects storage.
- [Rayfin CLI](https://learn.microsoft.com/en-us/fabric/apps/cli-reference) helps us: yes, because it covers connector and deployment commands.
- [Fabric app sharing](https://learn.microsoft.com/en-us/fabric/apps/share-app) helps us: yes, because we need to check dependency access.
- [Row-level security](https://tabulareditor.com/blog/row-level-security-in-power-bi-semantic-models) helps us: yes, because we need per-user read tests.
- [User Data Functions](https://learn.microsoft.com/en-us/fabric/data-engineering/user-data-functions/user-data-functions-overview) helps us: maybe, because they offer another write path.
- [Model and presentation logic](https://tabulareditor.com/blog/how-data-apps-make-semantic-models-better-in-fabric) helps us: yes, because it explains which calculations belong in D3.
- [Semantic model primer](https://tabulareditor.com/blog/what-is-a-semantic-model-in-power-bi-simple-guide) helps us: maybe, because it explains the source of our snapshot.
- [Agent-assisted modeling](https://tabulareditor.com/blog/agentic-development-of-semantic-models-in-simple-terms) helps us: no, because we are keeping the model.
- [Desktop for Apps overview](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-for-apps/overview) helps us: maybe, because it offers an alternate authoring route.
- [Power BI slicers](https://learn.microsoft.com/en-us/power-bi/visuals/power-bi-visualization-slicers) helps us: maybe, because they suggest filter controls.
- [Visual interactions](https://learn.microsoft.com/en-us/power-bi/create-reports/service-reports-visual-interactions) helps us: yes, because they give selection behaviors to test.
- [PBIP project overview](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-overview) helps us: no, because the post labels this PBIT but it covers PBIP.
- [Org Apps](https://learn.microsoft.com/en-us/power-bi/explore-reports/org-app-items) helps us: maybe, because we may distribute several items together.
- [Workspace apps](https://learn.microsoft.com/en-us/power-bi/explore-reports/end-user-apps) helps us: no, because these distribute Power BI content.
- [Performance Analyzer](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-performance-analyzer) helps us: maybe, because it exposes report queries for comparison.
- [Drill mode](https://learn.microsoft.com/en-us/power-bi/explore-reports/end-user-drill) helps us: maybe, because it illustrates hierarchy navigation.
- [Drillthrough](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-drillthrough) helps us: maybe, because it illustrates detail pages.
- [PBIR report folder](https://learn.microsoft.com/en-us/power-bi/developer/projects/projects-report) helps us: no, because we maintain D3 source.
- [PBIP explainer](https://tabulareditor.com/blog/pbip-for-models-and-reports) helps us: no, because we do not need report metadata.
- [Fabric CLI](https://learn.microsoft.com/en-us/rest/api/fabric/articles/fabric-command-line-interface) helps us: maybe, because it can locate workspace IDs.
- [OneLake overview](https://learn.microsoft.com/en-us/fabric/onelake/onelake-overview) helps us: maybe, because it explains asset storage.
- [Desktop setup](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-for-apps/setup) helps us: no, because we plan to keep our code.
- [Desktop publishing](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-for-apps/publish-app) helps us: maybe, because it covers sharing from Desktop.
- [Power BI accessibility](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-accessibility-overview) helps us: yes, because it suggests keyboard and screen reader checks.
- [Admin blocking controls](https://learn.microsoft.com/en-us/fabric/governance/block-unblock-fabric-apps) helps us: maybe, because they affect rollout.
- [Deployment pipelines](https://learn.microsoft.com/en-us/fabric/cicd/deployment-pipelines/intro-to-deployment-pipelines) helps us: maybe, because we need to verify app support separately.
- [Continuous integration](https://learn.microsoft.com/en-us/devops/develop/what-is-continuous-integration) helps us: maybe, because it gives general testing guidance.
- [Kurt Buhler archive](https://tabulareditor.com/blog/author/kurt-buhler) helps us: no, because it groups posts by author.
- [Ruben Van de Voorde archive](https://tabulareditor.com/blog/author/ruben-van-de-voorde) helps us: no, because it groups posts by author.
- [Semantic model articles](https://tabulareditor.com/blog/tag/semantic-model) helps us: maybe, because they provide modeling background.
- [Visualization articles](https://tabulareditor.com/blog/tag/data-visualization) helps us: maybe, because they offer design examples.
- [Fabric Apps articles](https://tabulareditor.com/blog/tag/fabric-apps) helps us: yes, because they collect follow-up coverage.
- [Data Apps articles](https://tabulareditor.com/blog/tag/data-apps) helps us: yes, because they focus on analytics apps.
- [This article](https://tabulareditor.com/blog/fabric-apps-explained-visualization-as-code-in-a-data-app-dashboard) helps us: yes, because it compares starters.

### Other hosts, described from the article only

These links were not opened. The host list was treated literally, including for other Microsoft and Tabular Editor subdomains.

- [Vega](https://vega.github.io/vega/) helps us: no, because we already render in D3.
- [Vega-Lite grammar](https://vega.github.io/vega-lite/) helps us: maybe, because it explains the sample specifications.
- [D3.js](https://d3js.org/) helps us: yes, because it powers our explorer.
- [Ignite announcements](https://news.microsoft.com/events/ignite/2026/book-of-news) helps us: maybe, because they date the release.
- [Fabric Apps overview redirect](https://go.microsoft.com/fwlink/?linkid=2356937) helps us: maybe, because it points to platform prerequisites.
- [GitHub Copilot](https://docs.github.com/en/copilot) helps us: no, because the migration needs no agent.
- [Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview) helps us: no, because the migration needs no agent.
- [Visualization paper](https://www.cs.umd.edu/~ben/papers/Shneiderman1996eyes.pdf) helps us: no, because it covers design theory.
- [FabCon announcement](https://azure.microsoft.com/en-us/blog/fabcon-and-sqlcon-2026-in-barcelona-building-the-data-foundation-for-microsoft-copilot-and-agents/) helps us: maybe, because it gives connector background.
- [DAX query editor](https://docs.tabulareditor.com/en/features/dax-query.html) helps us: maybe, because we could check results independently.
- [Agent design](https://www.anthropic.com/engineering/building-effective-agents) helps us: no, because it concerns automation.
- [LinkedIn demo](https://www.linkedin.com/posts/stempfle-philipp_at-fabcon-in-barcelona-microsoft-gave-a-ugcPost-7511308600674459648-iTZK/) helps us: no, because a preview cannot verify persistence.
- [DAX Studio](https://daxstudio.org/) helps us: maybe, because it can help validate queries.
- [Secret store](https://rayfin.ai/docs/deploy/secrets) helps us: maybe, because external APIs may need credentials.
- [Bun setup](https://bun.com/docs/installation#overview) helps us: no, because the runner is optional.
- [Tabular Editor CLI](https://docs.tabulareditor.com/en/cli/index.html) helps us: maybe, because it can inspect model metadata.
- [Power BI announcement](https://community.fabric.microsoft.com/blog/fbc_pbiupdatesblog/power-bi%E2%80%99s-next-chapter-the-evolution-of-business-intelligence/5369131) helps us: no, because it describes product direction.
- [SVG standard](https://www.w3.org/TR/SVG2/) helps us: maybe, because it can clarify rendering details.
- [Fabric Apps announcement](https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/from-prompt-to-production-whats-new-in-fabric-apps/5369134) helps us: maybe, because it describes monitoring.
- [Language model research](https://papers.nips.cc/paper_files/paper/2017/hash/3f5ee243547dee91fbd053c1c4a845aa-Abstract.html) helps us: no, because it does not address persistence.

## What I would reuse

1. Keep the D3 explorer and its snapshot while moving Decisions out of browser storage.
2. Test one Decision in a Universal App with Data enabled. Save it, reopen it in another session and verify the row independently.
3. Test whether a second user can change the first user's Decision. Check model read permissions separately.
4. Try one live DAX query against the snapshot before replacing the remaining reads.
5. Keep business measures in the model and selection behavior in D3.

## What to ignore

Skip a Vega-Lite rewrite and the Desktop demo for this test. Neither proves that Decisions persist. Leave the authors' speed estimates and preference for Bun out of the migration plan.
