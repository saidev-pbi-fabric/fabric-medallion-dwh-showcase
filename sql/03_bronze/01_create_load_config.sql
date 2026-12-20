/*
What it does:  Creates audit.load_config and seeds the six Phase 1 CSV sources.
Prerequisites: The audit schema exists in wh_dwh_medallion.
How to run:    Run this script in the Warehouse SQL editor. Run setup once at a time.
Expected:      A fresh setup has six active full-load rows with empty last-load fields.
               Rerunning inserts missing seed IDs and preserves existing rows.
*/

IF OBJECT_ID('audit.load_config', 'U') IS NULL
BEGIN
    CREATE TABLE audit.load_config (
        config_id      int           NOT NULL, -- Stable ID used to link load logs to this source.
        source_system  varchar(3)    NOT NULL, -- Identifies the CRM or ERP source system.
        entity         varchar(128)  NOT NULL, -- Identifies the source entity within that system.
        file_name      varchar(260)  NOT NULL, -- Preserves the original filename and case at landing.
        source_url     varchar(2048) NOT NULL, -- Points to the CSV at the pinned course commit.
        landing_folder varchar(512) NOT NULL, -- Gives the base Files path before the UTC date is appended.
        target_schema  varchar(128)  NOT NULL, -- Qualifies the Warehouse target table.
        target_table   varchar(128)  NOT NULL, -- Names the bronze table that receives the CSV.
        load_type      varchar(16)   NOT NULL, -- Selects the load mode, full for Phase 1.
        is_active      bit           NOT NULL, -- Controls whether pipeline Lookup includes this source.
        load_order     int           NOT NULL, -- Orders the source rows returned to the pipeline.
        last_load_utc  datetime2(6)  NULL,     -- Records the latest load time in UTC after the first run.
        last_status    varchar(32)   NULL,     -- Records the latest load outcome.
        last_row_count int           NULL      -- Records the latest load row count when available.
    );
END;

DECLARE @source_root varchar(256) = 'https://raw.githubusercontent.com/DataWithBaraa/sql-data-warehouse-project/aabd4928845a6a7c6f96de2e4b0832d6d2e07ab7/01_datasets/';

INSERT INTO audit.load_config (
    config_id, source_system, entity, file_name, source_url, landing_folder,
    target_schema, target_table, load_type, is_active, load_order,
    last_load_utc, last_status, last_row_count
)
SELECT
    seed.config_id, seed.source_system, seed.entity, seed.file_name,
    CONCAT(@source_root, 'source_', seed.source_system, '/', seed.file_name),
    CONCAT('Files/landing/', seed.source_system),
    'bronze', seed.target_table, 'full', 1, seed.config_id, NULL, NULL, NULL
FROM (
    SELECT 1 AS config_id, 'crm' AS source_system, 'cust_info' AS entity,
           'cust_info.csv' AS file_name, 'crm_cust_info' AS target_table
    UNION ALL SELECT 2, 'crm', 'prd_info',      'prd_info.csv',      'crm_prd_info'
    UNION ALL SELECT 3, 'crm', 'sales_details', 'sales_details.csv', 'crm_sales_details'
    UNION ALL SELECT 4, 'erp', 'cust_az12',     'CUST_AZ12.csv',    'erp_cust_az12'
    UNION ALL SELECT 5, 'erp', 'loc_a101',     'LOC_A101.csv',     'erp_loc_a101'
    UNION ALL SELECT 6, 'erp', 'px_cat_g1v2',   'PX_CAT_G1V2.csv',  'erp_px_cat_g1v2'
) AS seed
WHERE NOT EXISTS (
    SELECT 1
    FROM audit.load_config AS existing
    WHERE existing.config_id = seed.config_id
);
