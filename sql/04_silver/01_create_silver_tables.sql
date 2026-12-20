/*
Creates six silver data tables, the sales rejects and work tables, and the silver load log.
The silver and audit schemas must exist in wh_dwh_medallion.
Run this script in the Warehouse SQL editor before deploying the silver procedures.
All nine tables will exist. Rerunning preserves existing tables and rows.
An existing silver load log gets nullable attempt_id and load_attempt_id columns if missing.
Earlier rows keep NULL in each added column.
Deploy both procedures with the pipeline paused before allowing new silver runs.
The pipeline enforces one run at a time across bronze, silver load, and silver checks.
The started marker is a best-effort guard. With Warehouse snapshot isolation, a
conflicting concurrent write to the same table fails.
For procedure status, read the newest load_start_utc, then load_end_utc for that attempt.
A load procedure success with an attempt ID identifies a committed snapshot.
The checker requires the current snapshot and records its load attempt ID in the audit log.
*/

-- Warehouse does not support column defaults. The loader supplies dwh_create_date.
IF OBJECT_ID('silver.crm_cust_info', 'U') IS NULL
BEGIN
    CREATE TABLE silver.crm_cust_info (
        cst_id             int           NULL,
        cst_key            varchar(50)   NULL,
        cst_firstname      varchar(50)   NULL,
        cst_lastname       varchar(50)   NULL,
        cst_marital_status varchar(50)   NULL,
        cst_gndr           varchar(50)   NULL,
        cst_create_date    date          NULL,
        dwh_create_date    datetime2(6)  NOT NULL
    );
END;

IF OBJECT_ID('silver.crm_prd_info', 'U') IS NULL
BEGIN
    CREATE TABLE silver.crm_prd_info (
        prd_id             int           NULL,
        cat_id             varchar(50)   NULL,
        prd_key            varchar(50)   NULL,
        prd_nm             varchar(50)   NULL,
        prd_cost           int           NULL,
        prd_line           varchar(50)   NULL,
        prd_start_dt       date          NULL,
        prd_end_dt         date          NULL,
        dwh_create_date    datetime2(6)  NOT NULL
    );
END;

IF OBJECT_ID('silver.crm_sales_details', 'U') IS NULL
BEGIN
    CREATE TABLE silver.crm_sales_details (
        sls_ord_num        varchar(50)   NULL,
        sls_prd_key        varchar(50)   NULL,
        sls_cust_id        int           NULL,
        sls_order_dt       date          NULL,
        sls_ship_dt        date          NULL,
        sls_due_dt         date          NULL,
        sls_sales          int           NULL,
        sls_quantity       int           NULL,
        sls_price          int           NULL,
        dwh_create_date    datetime2(6)  NOT NULL
    );
END;

IF OBJECT_ID('silver.erp_cust_az12', 'U') IS NULL
BEGIN
    CREATE TABLE silver.erp_cust_az12 (
        cid                varchar(50)   NULL,
        bdate              date          NULL,
        gen                varchar(50)   NULL,
        dwh_create_date    datetime2(6)  NOT NULL
    );
END;

IF OBJECT_ID('silver.erp_loc_a101', 'U') IS NULL
BEGIN
    CREATE TABLE silver.erp_loc_a101 (
        cid                varchar(50)   NULL,
        cntry              varchar(50)   NULL,
        dwh_create_date    datetime2(6)  NOT NULL
    );
END;

IF OBJECT_ID('silver.erp_px_cat_g1v2', 'U') IS NULL
BEGIN
    CREATE TABLE silver.erp_px_cat_g1v2 (
        id                 varchar(50)   NULL,
        cat                varchar(50)   NULL,
        subcat             varchar(50)   NULL,
        maintenance        varchar(50)   NULL,
        dwh_create_date    datetime2(6)  NOT NULL
    );
END;

-- Keep the original bronze values for each rejected sales row.
IF OBJECT_ID('silver.sales_rejects', 'U') IS NULL
BEGIN
    CREATE TABLE silver.sales_rejects (
        run_id             varchar(64)   NOT NULL,
        sls_ord_num        varchar(50)   NULL,
        sls_prd_key        varchar(50)   NULL,
        sls_cust_id        int           NULL,
        sls_order_dt       int           NULL,
        sls_ship_dt        int           NULL,
        sls_due_dt         int           NULL,
        sls_sales          int           NULL,
        sls_quantity       int           NULL,
        sls_price          int           NULL,
        reject_reason      varchar(128)  NOT NULL,
        dwh_create_date    datetime2(6)  NOT NULL
    );
END;

-- Retain the latest committed sales classification for inspection.
IF OBJECT_ID('silver.sales_stage', 'U') IS NULL
BEGIN
    CREATE TABLE silver.sales_stage (
        sls_ord_num        varchar(50)   NULL,
        sls_prd_key        varchar(50)   NULL,
        sls_cust_id        int           NULL,
        sls_order_dt       int           NULL,
        sls_ship_dt        int           NULL,
        sls_due_dt         int           NULL,
        sls_sales          int           NULL,
        sls_quantity       int           NULL,
        sls_price          int           NULL,
        repaired_sales     bigint        NULL,
        repaired_price     bigint        NULL,
        reject_reason      varchar(128)  NULL
    );
END;

-- Each procedure appends a start and a finish with the same attempt ID.
-- Legacy starts with no attempt ID are matched by their procedure target and start time.
IF OBJECT_ID('audit.silver_load_log', 'U') IS NULL
BEGIN
    CREATE TABLE audit.silver_load_log (
        run_id             varchar(64)   NOT NULL,
        target_table       varchar(257)  NOT NULL,
        load_start_utc     datetime2(6)  NOT NULL,
        load_end_utc       datetime2(6)  NOT NULL,
        rows_loaded        int           NULL,
        status             varchar(32)   NOT NULL,
        error_message      varchar(max)  NULL,
        attempt_id         uniqueidentifier NULL,
        load_attempt_id    uniqueidentifier NULL
    );
END
ELSE IF NOT EXISTS (
    SELECT 1
    FROM sys.columns
    WHERE object_id = OBJECT_ID('audit.silver_load_log', 'U') AND name = 'attempt_id'
)
    ALTER TABLE audit.silver_load_log ADD attempt_id uniqueidentifier NULL;

IF NOT EXISTS (
    SELECT 1
    FROM sys.columns
    WHERE object_id = OBJECT_ID('audit.silver_load_log', 'U') AND name = 'load_attempt_id'
)
    ALTER TABLE audit.silver_load_log ADD load_attempt_id uniqueidentifier NULL;
