# Project requirements

Source: Data With Baraa, `sql-data-warehouse-project/02_docs/requirements.md` (MIT License, Copyright (c) 2024 Baraa Khatib Salkini), commit aabd492.
The course text is kept as is. The "In Fabric" notes are ours (2026-12-02).

## Building the data warehouse (data engineering)

### Objective
Develop a modern data warehouse using SQL Server to consolidate sales data, enabling analytical reporting and informed decision-making.
- In Fabric: one Fabric Warehouse (`wh_dwh_medallion`) instead of SQL Server, with schemas bronze, silver, gold and audit.

### Specifications
- **Data sources:** import data from two source systems (ERP and CRM) provided as CSV files.
  - In Fabric: a pipeline Copy activity gets the 6 CSV files from the course GitHub repo into the landing Lakehouse (`lh_dwh_landing`, `Files/landing/<source>/<load_date>/`). COPY INTO then loads bronze. The course uses BULK INSERT from a local disk, which Fabric does not have.
- **Data quality:** cleanse and resolve data quality issues prior to analysis.
  - In Fabric: the course silver rules, unchanged. We add a profile of the source files (docs/profile/) and two levels of checks: stopping checks on silver and gold, warning checks on bronze. Every result goes to `audit.dq_results`.
- **Integration:** combine both sources into a single, user-friendly data model designed for analytical queries.
  - In Fabric: the course star schema (dim_customers, dim_products, fact_sales), built as tables, not views (decision Q1, 2026-11-30).
- **Scope:** focus on the latest dataset only; historization of data is not required.
  - In Fabric: same. Full reload each run. History (SCD type 2) and incremental loads are Phase 2.
- **Documentation:** provide clear documentation of the data model to support both business stakeholders and analytics teams.
  - In Fabric: data catalog, naming conventions, architecture and data flow diagrams (Archify) in docs/.

## BI: analytics and reporting (data analysis)

### Objective
Develop SQL-based analytics to deliver detailed insights into customer behavior, product performance and sales trends.
- In Fabric: out of scope for Phase 1 (decision Q1, 2026-11-30: no semantic model or report). Gold tables are ready for this work.

## Our additions (not in the course)
- One pipeline that runs the full load on a schedule, with a pass or fail alert.
- Tests and evidence: row counts per layer, check results, run history.
