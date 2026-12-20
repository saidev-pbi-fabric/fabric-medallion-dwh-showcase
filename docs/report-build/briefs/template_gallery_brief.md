# Codex brief: template gallery page (write ONLY the one output file)

Real project practice. Never run bare `python` or interactive programs. Plain words, no em dashes. Output file: `docs/report-build/reference/template_gallery.html`. Change nothing else.

## Input
`docs/report-build/reference/template-catalog-run/rows_final.json`: 58 rows with family (bar-charts, kpi-cards, line-charts), name, folder, picture (raw GitHub URL), template_link, overview (true for 6), use_line (`<name> | Use: ... | Not when: ... | Looks like: ...`). Embed the rows as a JS array inside the page (strip the leading name from use_line; split Use / Not when / Looks like).

## Page
- Theme: read `~/.claude/skills/signature-design-system/SKILL.md` and use the Cohere light theme. All CSS and JS inline. No external fonts, scripts or CDN.
- Header: title "Power BI visual templates", one line: "58 pictures from Kurt Buhler's MacGuyver toolbox. Links only: pictures load from his public repo."
- Controls: filter buttons All, Bar charts, KPI cards, Line charts (with counts), a checkbox "Show overview pictures" (default on), a search box that matches name, Use and Not when. A live count "Showing N of 58".
- Grid of cards, responsive (auto-fill, min card width 260 px), no sideways scroll at 1366 px or at 800 px. Each card: the picture (loading="lazy", fixed aspect box with object-fit: contain, alt text = name), the name, "Use:" line, "Not when:" line, small family tag, link "Template folder" (template_link, opens in a new tab with rel="noopener"). Overview cards get an "Overview" tag.
- Footer: "Templates by Kurt Buhler (Data Goblins), custom non-commercial license: personal use and study allowed; commercial use needs his written permission; derivatives keep his notice. Links only, no copies. Not legal advice." plus a link to https://github.com/data-goblin/powerbi-macguyver-toolbox/blob/main/LICENSE.
- Accessible: buttons are real buttons with aria-pressed, visible focus, sufficient contrast.

## Done when
- The file opens with no console errors, shows 58 cards by default, filters and search work.
- Write a short note at the end of your reply: what you built and anything you could not do.
