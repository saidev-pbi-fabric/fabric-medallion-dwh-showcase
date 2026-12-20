# Model Overview: sm_dwh_sales

## Purpose

The model answers a Sales Director's five questions about sales from 2011 to 2013: the trend, the product mix, the markets, the customers, and the customer groups. It supports one decision: where to put sales effort and which product mix to back next year. The requester is a role made up for this learning project; the questions and rules come from [business_problem.md](../business_problem.md) (confirmed by Saidev's delegation on 2026-12-10, not inferred).

## Storage mode

Direct Lake on OneLake reads the gold Delta tables in the Fabric warehouse. Buyer Rank is a standalone calculated table with an imported series of percentages. After the gold load and calendar rebuild finish, frame the model to pick up the new Delta table versions.

## Scale

| | Count |
|---|---|
| Tables | 7 |
| Columns (total) | 48 |
| Measures | 32 |
| Relationships | 3 |
| Hierarchies | 2 |
| Calculation groups | 0 |
| Security roles | 0 |

Data: 60,398 sales lines, 27,659 orders, 18,484 buyers, 130 products sold, 29,356,250 in sales (no currency in the source).

## Business domains

Confirmed by the brief, not inferred:

- **Sales performance**: Sales, Date. Measures in folders 1 Base, 2 Ratios, 3 Time.
- **Product mix**: Product, Basket Type. Measures in folder 5 Basket, plus Sales Share.
- **Markets and customers**: Customer, Age Band. Measures in folders 4 Customers and 6 Age band.

## Key tables at a glance

| Table | Role | Grain | Notes |
|---|---|---|---|
| Sales | Fact | One row per sales order line | Holds all 32 measures in numbered display folders |
| Customer | Dimension | One row per customer | Key -1 is the Unknown row; no sale uses it |
| Product | Dimension | One row per current product | Current rows only; old product versions are a Phase 2 item |
| Date | Dimension, marked date table | One row per day | Joined on the order date only |
| Age Band | Lookup, no relationship | One row per band | Read by the Age Band measures |
| Basket Type | Lookup, no relationship | One row per basket type | Read by the Basket measures |
| Buyer Rank | Chart axis, no relationship | One row per whole percentage | Read by Cumulative Sales Share by Buyer Rank |

## Notable design choices

- Direct Lake reads the gold tables without an import copy.
- Two small static lookup tables (age band, basket type) with DAX measures, instead of new columns in gold. The Phase 1 gold load stayed unchanged; Phase 2 moves both into gold columns.
- Implicit measures and auto date tables are off. The model has 32 named measures and one Date table.
- The repo holds the model as TMDL files. Changes go through the repo, an upload script and the measure tests (see [model_design.md](../model_design.md) section 7).
- Every visible table, column and measure has a description, so Copilot and Fabric data agents can pick the right field.
