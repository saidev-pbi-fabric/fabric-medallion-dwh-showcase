# Fabric sales warehouse and Bundle Explorer

A sales manager at a fictional bike shop wants to understand customer purchases.
Which add-ons do customers buy with a bike, and do first-time buyers come back?
This learning project uses a public course sample (six ERP and CRM CSV files from a bike shop) to explore those questions through a warehouse, report and app.
The [app guide](apps/bundle-explorer-fabric/README.md) explains how to compare bundles and buyer returns.

This is a learning project with known limits. It loads data in full each run, the model has no row-level security, and the setup steps are not confirmed as a complete rebuild. See [setup](docs/setup.md) and [security](docs/security.md).

How this was built with Claude and Codex: [claude-codex-process](https://github.com/saidev-pbi-fabric/claude-codex-process).

## Results in numbers

- The first bronze run loaded six source tables, including 60,398 sales rows.
- The first silver run retained 60,398 sales rows; none of 37 stop checks failed.
- The first gold run produced 60,398 sales rows, 18,485 customer rows and 296 product rows.

These are recorded run results, not a promise about later runs.
See the [bronze](docs/proofs/wo-02-first-run/README.md), [silver](docs/proofs/silver-first-run/README.md) and [gold](docs/proofs/gold-first-run/README.md) evidence.

## What it looks like

The sales report, built on the semantic model (demo data):

![Sales report, summary page](docs/proofs/polish1/pbi/summary/default_canvas.png)

The Bundle and Return Explorer, a Fabric app that reads the same model live:

![Bundle and Return Explorer](docs/proofs/fabric-decisions/readme-shots/01-flow-all-countries.png)

Decisions saved in the app, kept per demo role (rows marked TEST are test data):

![Decisions drawer](docs/proofs/fabric-decisions/readme-shots/06-decisions-drawer.png)

## Architecture

![Build pipeline architecture](docs/diagrams/architecture.png)

Bronze is the raw copy.
Silver is cleaned data with course rules.
Gold is the star schema for reports.

```text
Source files
  ↓ Bronze
  ↓ Silver
  ↓ Gold
  ↓ Semantic model
  ↓ Report and app
```

The pipeline runs daily and sends alerts on failure.
The [orchestration evidence](docs/proofs/07_orchestration/README.md) records a good run on 2026-12-14.
It also records a [forced failure and its alerts](docs/proofs/07_orchestration/README.md).
That failed step still left the overall run marked Completed, so inspect the step results.
See the [app architecture](docs/diagrams/bundle-explorer-architecture.png).

## Trace one number

Total sales are 29,356,250 in the recorded run.
The source does not specify a currency.

- **Rule:** [Silver rules](docs/silver/silver_problems.md) recalculate missing, nonpositive or mismatched sales amounts using quantity and absolute source price.
- **Check:** The [gold run](docs/proofs/gold-first-run/README.md) reports a sales amount mismatch of zero and a fact total of 29,356,250.
- **Model:** The [model overview](docs/semantic/model-docs/model-overview.md) reports the same sales total.

## Human, AI and review

A human chose to set aside sales rows still invalid after the course repairs.
The [silver decisions](docs/silver/silver_problems.md#decisions-saidev-acting-as-business-owner) record that choice.
Six more dated decisions, with options and reasons, are in the [decision log](docs/decisions.md).
Codex contributed code and tests, while an independent review checked work before commits.
The [build process](docs/process/how-we-used-claude-and-codex.md) describes both contributions and the review loop.

## How to read this repo

Start with [setup](docs/setup.md), then examine the [execution plan](docs/execution-plan.md) and [run evidence](docs/proofs/).
Read [security](docs/security.md) before treating the app's roles as access controls.
The repository also holds pipeline definitions, warehouse scripts, model documentation and validation material.

## Known limits and next steps

The semantic model has no row-level security, and app roles are selected on screen.
Map roles to signed-in identities before using the workflow for real decisions.
Make the overall pipeline run fail after sending alerts.
The course uses full reloads; incremental loads and historical tracking are future work.
Three gold checks differ from the design note: date keys are not checked.
An unknown sales key fails the run after the load commits.
The date table can be wider than the sales dates.
See the [gold design](docs/gold/gold_design.md).
The app was tested with the signed-in owner and a signed-out visitor.
A signed-in user without model access was not tested.
