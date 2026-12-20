# Fabric app examples: public visual review

Reviewed 2026-12-19. [site] means visible in the public page or its still image, not a tested interaction; [inferred] is interpretation or a proposed adaptation. Local references: [example test](fabric-app-example-test.md) and [data facts](fabric-app-data-facts.md).

The [examples page](https://bipark.ai/fabric-apps/) labels three examples as Fabric apps and embeds a video and still for each. Its general offer mentions planning, approvals, writeback, sign-off and audit trails, but does not attribute those capabilities to a particular example. No separate app pages, live demo links, video descriptions or GitHub links appear in the examples section.

## App observations

### Strategic investment portfolio

- [site] [Page](https://bipark.ai/fabric-apps/), [still](https://bipark.ai/assets/work/portfolio.webp), [video](https://bipark.ai/assets/work/portfolio.mp4). The control screen shows a headline about decisions due, a delivery timeline comparing actual, baseline and forecast, confidence scores, a decision queue and a bottom KPI strip. Navigation labels are Control, Plan, Actions and Assure.
- [inferred] Business question: which portfolio commitments need intervention and who needs to decide? Visible controls include period selection, queue, intervention and timeline filters; their behavior is untested.
- [site] The image displays a workspace-connected indicator. [inferred] This is a visual claim, not proof of live semantic model queries, functions, persisted actions, comments or sign-off. Saved data and actual button behavior are unknown.

### Pourline: 3D frame tracker

- [site] [Page](https://bipark.ai/fabric-apps/), [still](https://bipark.ai/assets/work/pourline.webp), [video](https://bipark.ai/assets/work/pourline.mp4). A color-coded 3D construction frame is accompanied by conflict and risk figures, a short issue explanation and an Open the week board button. Tabs read The Frame, Week Board, Maturity, Plant & Supply, Commit and Brief.
- [inferred] Business question: where do construction sequencing or readiness conflicts threaten the next pour? The tabs and button suggest navigation, but no interaction was tested. The image shows a Fabric host around the app; it does not prove live queries or persistence.
- [inferred] Sign-off, comments, saved records and functions cannot be established from the still. The 3D graphic is specific to construction and is not needed for the sales screen.

### Financial model

- [site] [Page](https://bipark.ai/fabric-apps/), [still](https://bipark.ai/assets/work/financial-model.webp), [video](https://bipark.ai/assets/work/financial-model.mp4). The screen shows a result tree, a variance bridge, monthly bars and period selector; navigation includes Income, Opex, Capital, Forecast, Cash and Review. Controls include Save revision, Revisions, Export CSV, Print and Adjust forecast. The still labels the data as demo data and displays unsaved changes.
- [inferred] Business question: what drives the financial result and how does forecast compare with plan? The labels suggest adjustment and revision workflows; no click, saved revision, sign-off, comment, semantic model query or function was verified. Saved data is unknown.

## Eight ideas for the country control file

Estimates are rough first-version implementation hours per idea, not production estimates; they overlap and are not a project total. They assume agreed rules and an available data contract, and exclude tenant setup and acceptance testing.

1. [inferred] **Finding headline**, portfolio: place a fixed-rule sentence above the numbers, such as sales down while orders rose in 2012; show the comparison period and evidence. 6-12 h.
2. [inferred] **KPI strip**, portfolio: show 2013 sales, orders and sales per order for the selected country, with a clearly labelled comparison. 4-8 h.
3. [inferred] **Action queue**, portfolio: place Raise action beside a short list of open country/category actions, with owner and status if those fields are agreed. The screenshot shows a queue, not verified persistence. 8-16 h.
4. [inferred] **Prioritized exceptions**, portfolio and Pourline: rank a small set of rule-based category changes and pair color with text; keep country n/a visible as its own group. 6-12 h.
5. [inferred] **Issue explanation**, Pourline: show a short finding with the supporting country/category values and period, then offer Raise action. Do not infer a cause from a change in sales. 4-8 h.
6. [inferred] **Target comparison**, financial model: show 2013 baseline next to editable 2014 targets by country and category, with a difference column. The facts note identifies 21 target cells; 2014 actuals are partial, so do not present them as a full-year comparison. 8-16 h.
7. [inferred] **Revision and sign-off history**, financial model controls and the tested local Caldova example: append target changes, actions and sign-off records with author, time and note. Screenshot labels alone do not prove saving; define roles and server-side concurrency separately. 12-24 h.
8. [inferred] **Drivers at a glance**, financial model: use a simple country/category table and product gainers or decliners to explain movement. Defer monthly charts until the blank month query is fixed. 8-16 h.

[inferred] Prefer one compact country screen over copying a multi-page portfolio shell or a 3D tracker. The local examples support append-only records and fixed-rule findings as implementation candidates, but live host integration and server-side lock guarantees remain unverified.

## Public code and licenses

No repository link was listed for any of the three examples on the reviewed page. Public source and licenses are therefore **not established**; this does not prove the code is private or unlicensed. No repository was cloned.

## Gaps

- The page HTML and all three still images were read. All three MP4 URLs returned duration metadata, but the videos were not visually reviewed: the attempted frame extraction was rejected by the execution approval system. Screens beyond the stills, motion, interactions and any additional content remain unverified.
- No app-specific description, interactive demo or code link was listed in the examples section. The general site navigation was not treated as app-specific evidence.
- The page's Fabric claims and the screenshot host chrome are not proof of persisted writes, semantic model queries or functions. No sign-in, forms, installer download or deployment was performed.
