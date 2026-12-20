/*
What it does:  Creates audit tables for bronze loads and data quality checks.
Prerequisites: The audit schema exists in wh_dwh_medallion.
How to run:    Run this script in the Warehouse SQL editor before the first load.
Expected:      audit.bronze_load_log and audit.dq_results exist after execution.
               Running the script again preserves existing audit rows.
*/

IF OBJECT_ID('audit.bronze_load_log', 'U') IS NULL
BEGIN
    CREATE TABLE audit.bronze_load_log (
        run_id         varchar(64)  NOT NULL,
        config_id      int          NOT NULL,
        target_table   varchar(257) NOT NULL,
        load_start_utc datetime2(6) NOT NULL,
        load_end_utc   datetime2(6) NULL,
        rows_loaded    int          NULL,
        status         varchar(32)  NOT NULL,
        error_message  varchar(max) NULL
    );
END;

IF OBJECT_ID('audit.dq_results', 'U') IS NULL
BEGIN
    CREATE TABLE audit.dq_results (
        run_id       varchar(64)  NOT NULL,
        layer        varchar(16)  NOT NULL,
        check_name   varchar(128) NOT NULL,
        target_table varchar(257) NOT NULL,
        issue_count  int          NOT NULL,
        severity     varchar(16)  NOT NULL, -- Bronze check writers supply 'warning'.
        checked_utc  datetime2(6) NOT NULL
    );
END;
