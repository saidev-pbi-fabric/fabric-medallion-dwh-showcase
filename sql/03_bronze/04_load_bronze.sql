/*
What it does:  Reloads the active bronze tables from OneLake and records each file's outcome.
Prerequisites: Apply scripts 01 through 03 in this folder. The executing identity
               needs access to the landing files and permission to load and audit.
How to run:    The workspace and lakehouse IDs are set in the script (from REFERENCES.md).
               Run this script in the Warehouse SQL editor. Call the procedure
               after landing succeeds, with the pipeline run ID and UTC folder date.
Expected:      One audit row per run and file. A failed reload rolls back that
               table, records the error, and causes the call to fail after all files.
*/

CREATE OR ALTER PROCEDURE bronze.load_bronze
    @run_id varchar(64),
    @run_date varchar(10)
AS
BEGIN
    SET NOCOUNT ON;

    -- IDs from REFERENCES.md: learning workspace and lakehouse lh_dwh_landing.
    DECLARE @workspace_id varchar(36) = '<WORKSPACE_ID>';
    DECLARE @lakehouse_id varchar(36) = '<LAKEHOUSE_ID>';

    IF @workspace_id = '<workspace-id>' OR @lakehouse_id = '<lakehouse-id>'
        THROW 50001, 'Set the OneLake workspace and lakehouse IDs in bronze.load_bronze.', 1;

    IF NULLIF(TRIM(@run_id), '') IS NULL OR LEN(@run_date) <> 10
        OR TRY_CONVERT(date, @run_date, 23) IS NULL
        OR CONVERT(varchar(10), TRY_CONVERT(date, @run_date, 23), 23) <> @run_date
        THROW 50002, 'Supply a run ID and a UTC folder date in yyyy-MM-dd format.', 1;

    DECLARE @config_id int, @load_order int;
    DECLARE @previous_config_id int, @previous_load_order int;
    DECLARE @target_schema varchar(128), @target_table varchar(128);
    DECLARE @landing_folder varchar(512), @file_name varchar(260);
    DECLARE @target_name varchar(257), @quoted_target nvarchar(517);
    DECLARE @file_url varchar(1024), @sql nvarchar(max);
    DECLARE @rows_loaded int, @load_end_utc datetime2(6), @error_message varchar(max);
    DECLARE @failed_files int = 0;

    WHILE 1 = 1
    BEGIN
        SET @config_id = NULL;

        SELECT TOP (1)
            @config_id = config_id,
            @load_order = load_order,
            @target_schema = target_schema,
            @target_table = target_table,
            @landing_folder = landing_folder,
            @file_name = file_name
        FROM audit.load_config
        WHERE is_active = 1
          AND (@previous_config_id IS NULL OR load_order > @previous_load_order
               OR (load_order = @previous_load_order AND config_id > @previous_config_id))
        ORDER BY load_order, config_id;

        IF @config_id IS NULL
            BREAK;

        SET @previous_config_id = @config_id;
        SET @previous_load_order = @load_order;
        SET @target_name = CONCAT(@target_schema, '.', @target_table);
        SET @quoted_target = QUOTENAME(@target_schema) + N'.' + QUOTENAME(@target_table);
        SET @file_url = CONCAT('https://onelake.dfs.fabric.microsoft.com/', @workspace_id, '/',
                               @lakehouse_id, '/', @landing_folder, '/', @run_date, '/', @file_name);

        -- Reuse the same audit key when an activity retries within a pipeline run.
        BEGIN TRANSACTION;
        DELETE FROM audit.bronze_load_log
        WHERE run_id = @run_id AND config_id = @config_id;

        INSERT INTO audit.bronze_load_log (run_id, config_id, target_table, load_start_utc, status)
        VALUES (@run_id, @config_id, @target_name, GETUTCDATE(), 'started');
        COMMIT TRANSACTION;

        -- The six profile formats are UTF-8 and CRLF, with zero quoted fields.
        -- The default Fabric parser accepts CRLF. Keep standard comma and quote handling.
        -- https://learn.microsoft.com/en-us/sql/t-sql/statements/copy-into-transact-sql?view=fabric&preserve-view=true#arguments-1
        SET @sql = N'TRUNCATE TABLE ' + @quoted_target + N';
COPY INTO ' + @quoted_target + N'
FROM ''' + REPLACE(@file_url, '''', '''''') + N'''
WITH (FILE_TYPE = ''CSV'', FIRSTROW = 2, FIELDTERMINATOR = '','', FIELDQUOTE = ''"'',
      ENCODING = ''UTF8'', DATEFORMAT = ''ymd'', MAXERRORS = 0);
SELECT @rows = COUNT(*) FROM ' + @quoted_target + N';';

        BEGIN TRY
            BEGIN TRANSACTION;

            EXEC sys.sp_executesql @sql, N'@rows int OUTPUT', @rows = @rows_loaded OUTPUT;
            SET @load_end_utc = GETUTCDATE();

            UPDATE audit.bronze_load_log
            SET load_end_utc = @load_end_utc, rows_loaded = @rows_loaded, status = 'succeeded'
            WHERE run_id = @run_id AND config_id = @config_id;

            UPDATE audit.load_config
            SET last_load_utc = @load_end_utc, last_status = 'succeeded', last_row_count = @rows_loaded
            WHERE config_id = @config_id;

            COMMIT TRANSACTION;
        END TRY
        BEGIN CATCH
            SET @error_message = ERROR_MESSAGE();
            IF @@TRANCOUNT > 0
                ROLLBACK TRANSACTION;

            SET @load_end_utc = GETUTCDATE();
            SET @failed_files += 1;

            BEGIN TRANSACTION;

            UPDATE audit.bronze_load_log
            SET load_end_utc = @load_end_utc, rows_loaded = NULL, status = 'failed',
                error_message = @error_message
            WHERE run_id = @run_id AND config_id = @config_id;

            UPDATE audit.load_config
            SET last_load_utc = @load_end_utc, last_status = 'failed', last_row_count = NULL
            WHERE config_id = @config_id;

            COMMIT TRANSACTION;
        END CATCH;
    END;

    IF @failed_files > 0
        THROW 50003, 'Bronze reload failed. See audit.bronze_load_log for file errors by run ID.', 1;
END;
