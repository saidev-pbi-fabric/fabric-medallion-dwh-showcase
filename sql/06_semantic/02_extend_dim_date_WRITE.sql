/*
   What: Rebuild gold.dim_date for whole calendar years across dated sales.
   Needs: A completed gold load and Warehouse write access.
   Run: Execute the whole file after each gold load and before model framing.
   Expected: One row per day, including month_start. Current data yields
             2010-01-01 through 2014-12-31. Safe to rerun.
*/
BEGIN TRY
    BEGIN TRANSACTION;

    DECLARE @first_sale date, @last_sale date;
    SELECT @first_sale = MIN(order_date), @last_sale = MAX(order_date)
    FROM gold.fact_sales;

    IF @first_sale IS NULL
        THROW 50016, 'Gold has no dated sales. Calendar was left unchanged.', 1;

    DECLARE @first_date date = DATEFROMPARTS(YEAR(@first_sale), 1, 1);
    DECLARE @last_date date = DATEFROMPARTS(YEAR(@last_sale), 12, 31);
    DECLARE @last_offset int = DATEDIFF(day, @first_date, @last_date);

    IF NOT EXISTS (
        SELECT 1
        FROM sys.columns
        WHERE object_id = OBJECT_ID('gold.dim_date') AND name = 'month_start'
    )
        ALTER TABLE gold.dim_date ADD month_start date NULL;

    TRUNCATE TABLE gold.dim_date;

    -- Compile the insert after the possible schema change.
    EXEC sp_executesql N'
        WITH calendar AS (
            SELECT DATEADD(day, value, @first_date) AS full_date
            FROM GENERATE_SERIES(0, @last_offset, 1)
        )
        INSERT INTO gold.dim_date (
            date_key, full_date, [year], [quarter], month_number, month_name,
            week_day_number, week_day_name, month_start
        )
        SELECT CONVERT(int, CONVERT(char(8), full_date, 112)), full_date,
               YEAR(full_date), DATEPART(quarter, full_date), MONTH(full_date),
               DATENAME(month, full_date),
               ((DATEDIFF(day, CAST(''19000101'' AS date), full_date) % 7 + 7) % 7) + 1,
               DATENAME(weekday, full_date),
               DATEFROMPARTS(YEAR(full_date), MONTH(full_date), 1)
        FROM calendar;',
        N'@first_date date, @last_offset int', @first_date, @last_offset;

    COMMIT TRANSACTION;
END TRY
BEGIN CATCH
    IF @@TRANCOUNT > 0 ROLLBACK TRANSACTION;
    THROW;
END CATCH;
