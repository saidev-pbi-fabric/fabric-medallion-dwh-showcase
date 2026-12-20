/*
Creates the four gold tables and the append-only gold load log.
The gold and audit schemas must already exist.
Run this script in the Warehouse SQL editor before deploying the gold procedures.
All five tables are available after the script runs. Reruns keep existing rows.
*/

IF OBJECT_ID('gold.dim_customers', 'U') IS NULL
BEGIN
    CREATE TABLE gold.dim_customers (
        customer_key    int         NOT NULL,
        customer_id     int         NULL,
        customer_number varchar(50) NULL,
        first_name      varchar(50) NULL,
        last_name       varchar(50) NULL,
        country         varchar(50) NULL,
        marital_status  varchar(50) NULL,
        gender          varchar(50) NULL,
        birthdate       date        NULL,
        create_date     date        NULL
    );
END;

IF OBJECT_ID('gold.dim_products', 'U') IS NULL
BEGIN
    CREATE TABLE gold.dim_products (
        product_key    int         NOT NULL,
        product_id     int         NULL,
        product_number varchar(50) NULL,
        product_name   varchar(50) NULL,
        category_id    varchar(50) NULL,
        category       varchar(50) NULL,
        subcategory    varchar(50) NULL,
        maintenance    varchar(50) NULL,
        cost           int         NULL,
        product_line   varchar(50) NULL,
        start_date     date        NULL
    );
END;

IF OBJECT_ID('gold.dim_date', 'U') IS NULL
BEGIN
    CREATE TABLE gold.dim_date (
        date_key        int         NOT NULL,
        full_date       date        NOT NULL,
        [year]          int         NOT NULL,
        [quarter]       int         NOT NULL,
        month_number    int         NOT NULL,
        month_name      varchar(20) NOT NULL,
        week_day_number int         NOT NULL,
        week_day_name   varchar(20) NOT NULL
    );
END;

IF OBJECT_ID('gold.fact_sales', 'U') IS NULL
BEGIN
    CREATE TABLE gold.fact_sales (
        order_number  varchar(50) NULL,
        product_key   int         NOT NULL,
        customer_key  int         NOT NULL,
        order_date    date        NULL,
        shipping_date date        NULL,
        due_date      date        NULL,
        sales_amount  int         NULL,
        quantity      int         NULL,
        price         int         NULL
    );
END;

IF OBJECT_ID('audit.gold_load_log', 'U') IS NULL
BEGIN
    CREATE TABLE audit.gold_load_log (
        run_id          varchar(64)      NOT NULL,
        target_table    varchar(257)     NOT NULL,
        load_start_utc  datetime2(6)     NOT NULL,
        load_end_utc    datetime2(6)     NOT NULL,
        rows_loaded     int             NULL,
        status          varchar(32)      NOT NULL,
        error_message   varchar(max)     NULL,
        attempt_id      uniqueidentifier NULL,
        load_attempt_id uniqueidentifier NULL
    );
END;
