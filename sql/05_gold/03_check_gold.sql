/*
Checks the current gold tables against the silver sales for the pipeline run.
Deploy the gold tables and loader and create audit.dq_results first.
Call gold.check_gold outside a transaction with the successful gold load's run ID
before starting another pipeline run.
The gold success event must reference the latest silver load attempt.
The four stop checks include duplicate product numbers outside the unknown row.
Each completed set of checks appends six counts to audit.dq_results. The procedure
records its attempt in audit.gold_load_log and raises stop failures after the counts commit.
*/

CREATE OR ALTER PROCEDURE gold.check_gold
    @run_id varchar(64)
AS
BEGIN
    SET NOCOUNT ON;

    IF NULLIF(TRIM(@run_id), '') IS NULL
        THROW 50017, 'Supply the pipeline run ID to gold.check_gold.', 1;

    IF @@TRANCOUNT > 0
        THROW 50008, 'Call gold.check_gold outside a transaction.', 1;

    SET IMPLICIT_TRANSACTIONS OFF;

    DECLARE @attempt_id uniqueidentifier = NEWID();
    DECLARE @procedure_target varchar(257) = 'gold.check_gold';
    DECLARE @checked_utc datetime2(6) = SYSUTCDATETIME();
    DECLARE @previous_event_utc datetime2(6), @check_end_utc datetime2(6);
    DECLARE @load_attempt_id uniqueidentifier, @current_load_attempt_id uniqueidentifier;
    DECLARE @verified_silver_attempt_id uniqueidentifier, @latest_silver_attempt_id uniqueidentifier;
    DECLARE @load_status varchar(32);
    DECLARE @unknown_key int = -1, @not_available varchar(50) = 'n/a';
    DECLARE @gold_rows bigint, @silver_rows bigint, @gold_sales bigint, @silver_sales bigint;
    DECLARE @has_errors bit = 0;
    DECLARE @check_error nvarchar(4000), @logging_error nvarchar(4000), @combined_error nvarchar(2048);

    SELECT @previous_event_utc = MAX(load_end_utc)
    FROM audit.gold_load_log
    WHERE run_id = @run_id;

    IF @checked_utc <= @previous_event_utc
        SET @checked_utc = DATEADD(microsecond, 1, @previous_event_utc);

    -- Close abandoned attempts for this run and record the new start together.
    ;WITH open_attempts AS (
        SELECT started.run_id, started.target_table, started.attempt_id,
               started.load_attempt_id, started.load_start_utc
        FROM audit.gold_load_log AS started
        WHERE started.status = 'started'
          AND NOT EXISTS (
              SELECT 1
              FROM audit.gold_load_log AS finished
              WHERE finished.run_id = started.run_id
                AND finished.target_table = started.target_table
                AND finished.attempt_id = started.attempt_id
                AND finished.status IN ('succeeded', 'failed')
          )
    ), attempt_events AS (
        SELECT @run_id AS run_id, @procedure_target AS target_table,
               @attempt_id AS attempt_id, CAST(NULL AS uniqueidentifier) AS load_attempt_id,
               @checked_utc AS load_start_utc,
               'started' AS status, CAST(NULL AS varchar(max)) AS error_message
        UNION ALL
        SELECT run_id, target_table, attempt_id, load_attempt_id, load_start_utc, 'failed',
               'Unfinished attempt closed by a retry of the same run ID.'
        FROM open_attempts
        WHERE run_id = @run_id
    )
    INSERT INTO audit.gold_load_log (
        run_id, target_table, attempt_id, load_attempt_id, load_start_utc, load_end_utc, status, error_message
    )
    SELECT run_id, target_table, attempt_id, load_attempt_id, load_start_utc, @checked_utc, status, error_message
    FROM attempt_events
    WHERE NOT EXISTS (SELECT 1 FROM open_attempts WHERE run_id <> @run_id);

    IF @@ROWCOUNT = 0
        THROW 50013, 'Another gold run has an unfinished attempt.', 1;

    BEGIN TRY
        BEGIN TRANSACTION;

        SELECT TOP (1) @load_attempt_id = attempt_id, @load_status = status,
                       @verified_silver_attempt_id = load_attempt_id
        FROM audit.gold_load_log
        WHERE run_id = @run_id AND target_table = 'gold.load_gold'
        ORDER BY load_start_utc DESC, load_end_utc DESC;

        SELECT TOP (1) @current_load_attempt_id = attempt_id
        FROM audit.gold_load_log
        WHERE target_table = 'gold.load_gold' AND status = 'succeeded'
        ORDER BY load_end_utc DESC, load_start_utc DESC;

        IF @load_attempt_id IS NULL OR @load_status <> 'succeeded'
           OR @current_load_attempt_id IS NULL OR @current_load_attempt_id <> @load_attempt_id
            THROW 50018, 'Gold checks require the current successful gold load for this run ID.', 1;

        IF @verified_silver_attempt_id IS NULL
            THROW 50021, 'The gold load success event has no verified silver attempt ID. Reload gold before checking.', 1;

        SELECT TOP (1) @latest_silver_attempt_id = attempt_id
        FROM audit.silver_load_log
        WHERE target_table = 'silver.load_silver'
        ORDER BY load_start_utc DESC, load_end_utc DESC;

        IF @latest_silver_attempt_id IS NULL OR @latest_silver_attempt_id <> @verified_silver_attempt_id
            THROW 50021, 'The latest silver load attempt does not match the silver attempt ID recorded by the gold load.', 1;

        SELECT @gold_rows = COUNT_BIG(*), @gold_sales = SUM(CAST(sales_amount AS bigint))
        FROM gold.fact_sales;

        SELECT @silver_rows = COUNT_BIG(*), @silver_sales = SUM(CAST(sls_sales AS bigint))
        FROM silver.crm_sales_details;

        INSERT INTO audit.dq_results (run_id, layer, check_name, target_table, issue_count, severity, checked_utc)
        SELECT @run_id, 'gold', check_name, target_table, issue_count, severity, @checked_utc
        FROM (
            SELECT 'duplicate_dimension_keys' AS check_name, 'gold.dim_customers / gold.dim_products' AS target_table,
                   COUNT(*) AS issue_count, 'error' AS severity
            FROM (
                SELECT 1 AS duplicate_group
                FROM gold.dim_customers
                GROUP BY customer_key HAVING COUNT(*) > 1
                UNION ALL
                SELECT 1
                FROM gold.dim_products
                GROUP BY product_key HAVING COUNT(*) > 1
                UNION ALL
                SELECT 1
                FROM gold.dim_products
                WHERE product_key <> @unknown_key
                GROUP BY product_number HAVING COUNT(*) > 1
            ) AS duplicate_keys

            UNION ALL

            SELECT 'unknown_or_null_sales_key', 'gold.fact_sales', COUNT(*), 'error'
            FROM gold.fact_sales
            WHERE product_key = @unknown_key OR product_key IS NULL
               OR customer_key = @unknown_key OR customer_key IS NULL

            UNION ALL

            SELECT 'sales_row_count_mismatch', 'gold.fact_sales',
                   CASE WHEN @gold_rows = @silver_rows THEN 0 ELSE 1 END, 'error'

            UNION ALL

            SELECT 'sales_amount_mismatch', 'gold.fact_sales',
                   CASE WHEN @gold_sales = @silver_sales OR (@gold_sales IS NULL AND @silver_sales IS NULL)
                        THEN 0 ELSE 1 END, 'error'

            UNION ALL

            SELECT 'product_category_missing', 'gold.dim_products', COUNT(*), 'warning'
            FROM gold.dim_products
            WHERE product_key <> @unknown_key AND category = @not_available

            UNION ALL

            SELECT 'customer_country_or_birthdate_missing', 'gold.dim_customers', COUNT(*), 'warning'
            FROM gold.dim_customers
            WHERE customer_key <> @unknown_key
              AND (country = @not_available OR country IS NULL OR birthdate IS NULL)
        ) AS checks;

        IF EXISTS (
            SELECT 1 FROM audit.dq_results
            WHERE run_id = @run_id AND layer = 'gold' AND checked_utc = @checked_utc
              AND severity = 'error' AND issue_count > 0
        )
            SET @has_errors = 1;

        SET @check_end_utc = SYSUTCDATETIME();
        IF @check_end_utc <= @checked_utc
            SET @check_end_utc = DATEADD(microsecond, 1, @checked_utc);

        INSERT INTO audit.gold_load_log (
            run_id, target_table, attempt_id, load_attempt_id, load_start_utc, load_end_utc, status, error_message
        )
        VALUES (
            @run_id, @procedure_target, @attempt_id, @load_attempt_id, @checked_utc, @check_end_utc,
            CASE WHEN @has_errors = 1 THEN 'failed' ELSE 'succeeded' END,
            CASE WHEN @has_errors = 1 THEN 'Gold quality checks failed. See audit.dq_results.' END
        );

        COMMIT TRANSACTION;
    END TRY
    BEGIN CATCH
        SET @check_error = ERROR_MESSAGE();
        IF @@TRANCOUNT > 0
            ROLLBACK TRANSACTION;

        BEGIN TRY
            SET @check_end_utc = SYSUTCDATETIME();
            IF @check_end_utc <= @checked_utc
                SET @check_end_utc = DATEADD(microsecond, 1, @checked_utc);

            INSERT INTO audit.gold_load_log (
                run_id, target_table, attempt_id, load_attempt_id, load_start_utc, load_end_utc, status, error_message
            )
            VALUES (@run_id, @procedure_target, @attempt_id, @load_attempt_id, @checked_utc,
                    @check_end_utc, 'failed', @check_error);
        END TRY
        BEGIN CATCH
            SET @logging_error = ERROR_MESSAGE();
            SET @combined_error = N'Gold check failed. ' + REPLACE(LEFT(@check_error, 490), N'%', N'%%')
                + N' Failure logging also failed. ' + REPLACE(LEFT(@logging_error, 490), N'%', N'%%');
            THROW 50019, @combined_error, 1;
        END CATCH;

        THROW;
    END CATCH;

    IF @has_errors = 1
        THROW 50020, 'Gold quality checks failed. See audit.dq_results for counts by run ID.', 1;
END;
