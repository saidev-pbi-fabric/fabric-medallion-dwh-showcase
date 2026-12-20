# Step 3: Bronze layer

In this Fabric medallion warehouse, bronze holds a raw copy of the 6 CRM and ERP source CSV files. Each warehouse column has a data type and can hold nulls. The tables have no keys. Bronze loads the data as is. Cleaning starts in silver.

![Bronze data flow](diagrams/bronze-data-flow.svg)

Read left to right from GitHub through the pipeline and Lakehouse to the warehouse tables.

## How a run works

1. Lookup reads the 6 active rows in `audit.load_config`.
2. ForEach copies each file from GitHub over HTTP in binary mode into a Lakehouse folder named for the run's UTC date.
3. `load_bronze` empties each bronze table and loads it from the landed CSV with `COPY INTO`.
4. `check_bronze` records 6 warning counts.

## What each run keeps

The Lakehouse keeps files by UTC date. Runs on the same date use the same folder for each source. The bronze tables hold only the latest load. The audit tables keep one set of load and warning rows per run.

## Proof

- [Fabric workspace folders](proofs/step-01-workspace-state/README.md)
- [Load config setup](proofs/wo-02-step-a-config-table/README.md)
- [Bronze and audit table setup](proofs/wo-02-step-c-bronze-tables/README.md)
- [Lookup and ForEach pipeline setup](proofs/wo-02-pipeline-foreach/README.md)
- [First run results](proofs/wo-02-first-run/README.md)
- [Rerun test](proofs/wo-02-second-run/README.md)

Both runs had the same row counts (18494, 397, 60398, 18484, 18484, 37). The load log held 12 rows across the two runs.

## Code

[Bronze SQL scripts](../sql/03_bronze/)
