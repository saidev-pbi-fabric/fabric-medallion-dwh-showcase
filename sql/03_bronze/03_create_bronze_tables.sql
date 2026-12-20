/*
What it does:  Creates six nullable bronze tables in CSV column order.
Prerequisites: The bronze schema exists in wh_dwh_medallion.
How to run:    Run this script in the Warehouse SQL editor.
Expected:      Six tables exist. Rerunning preserves existing tables and rows.
               All text max_len values in docs/profile/profile_facts.json fit
               the course widths.
*/

IF OBJECT_ID('bronze.crm_cust_info', 'U') IS NULL
BEGIN
    CREATE TABLE bronze.crm_cust_info (
        cst_id             int         NULL,
        cst_key            varchar(50) NULL,
        cst_firstname      varchar(50) NULL,
        cst_lastname       varchar(50) NULL,
        cst_marital_status varchar(50) NULL,
        cst_gndr           varchar(50) NULL,
        cst_create_date    date        NULL
    );
END;

IF OBJECT_ID('bronze.crm_prd_info', 'U') IS NULL
BEGIN
    CREATE TABLE bronze.crm_prd_info (
        prd_id       int          NULL,
        prd_key      varchar(50)  NULL,
        prd_nm       varchar(50)  NULL,
        prd_cost     int          NULL,
        prd_line     varchar(50)  NULL,
        prd_start_dt datetime2(6) NULL,
        prd_end_dt   datetime2(6) NULL
    );
END;

IF OBJECT_ID('bronze.crm_sales_details', 'U') IS NULL
BEGIN
    CREATE TABLE bronze.crm_sales_details (
        sls_ord_num  varchar(50) NULL,
        sls_prd_key  varchar(50) NULL,
        sls_cust_id  int         NULL,
        sls_order_dt int         NULL,
        sls_ship_dt  int         NULL,
        sls_due_dt   int         NULL,
        sls_sales    int         NULL,
        sls_quantity int         NULL,
        sls_price    int         NULL
    );
END;

IF OBJECT_ID('bronze.erp_loc_a101', 'U') IS NULL
BEGIN
    CREATE TABLE bronze.erp_loc_a101 (
        cid   varchar(50) NULL,
        cntry varchar(50) NULL
    );
END;

IF OBJECT_ID('bronze.erp_cust_az12', 'U') IS NULL
BEGIN
    CREATE TABLE bronze.erp_cust_az12 (
        cid   varchar(50) NULL,
        bdate date        NULL,
        gen   varchar(50) NULL
    );
END;

IF OBJECT_ID('bronze.erp_px_cat_g1v2', 'U') IS NULL
BEGIN
    CREATE TABLE bronze.erp_px_cat_g1v2 (
        id          varchar(50) NULL,
        cat         varchar(50) NULL,
        subcat      varchar(50) NULL,
        maintenance varchar(50) NULL
    );
END;
