/*
   What: Check calendar bounds, unique dates and keys, gaps, blanks and gold joins.
   Needs: Warehouse read access after 02_extend_dim_date_WRITE.sql.
   Run: Execute both result sets in the Warehouse.
   Expected: calendar_status PASS (2010-01-01 to 2014-12-31, 1,826 days
             on this dataset). All orphan counts are zero. Undated lines
             are intentional and reported separately.
*/
WITH coverage AS (
    SELECT MIN(order_date) AS first_sale, MAX(order_date) AS last_sale
    FROM gold.fact_sales
), calendar AS (
    SELECT MIN(full_date) AS first_date, MAX(full_date) AS last_date,
           COUNT(*) AS total_rows, COUNT(DISTINCT full_date) AS distinct_dates,
           COUNT(DISTINCT date_key) AS distinct_keys,
           COUNT(CASE WHEN date_key IS NULL OR full_date IS NULL OR month_start IS NULL
                           OR [year] IS NULL OR [quarter] IS NULL
                           OR month_number IS NULL OR NULLIF(month_name, '') IS NULL
                           OR week_day_number IS NULL OR NULLIF(week_day_name, '') IS NULL
                      THEN 1 END) AS blank_rows,
           COUNT(CASE WHEN date_key <> CONVERT(int, CONVERT(char(8), full_date, 112))
                           OR month_start <> DATEFROMPARTS(YEAR(full_date), MONTH(full_date), 1)
                      THEN 1 END) AS bad_keys_or_month_starts
    FROM gold.dim_date
)
SELECT CASE WHEN total_rows > 0
                 AND first_date = DATEFROMPARTS(YEAR(first_sale), 1, 1)
                 AND last_date = DATEFROMPARTS(YEAR(last_sale), 12, 31)
                 AND total_rows = distinct_dates AND total_rows = distinct_keys
                 AND distinct_dates = DATEDIFF(day, first_date, last_date) + 1
                 AND blank_rows = 0 AND bad_keys_or_month_starts = 0
            THEN 'PASS' ELSE 'FAIL' END AS calendar_status,
       first_date, last_date, first_sale, last_sale, total_rows,
       total_rows - distinct_dates AS extra_date_rows,
       total_rows - distinct_keys AS extra_key_rows,
       DATEDIFF(day, first_date, last_date) + 1 - distinct_dates AS gap_days,
       blank_rows, bad_keys_or_month_starts
FROM calendar CROSS JOIN coverage;

SELECT COUNT(CASE WHEN f.order_date IS NOT NULL AND d.full_date IS NULL THEN 1 END) AS orphan_dates,
       COUNT(CASE WHEN c.customer_key IS NULL THEN 1 END) AS orphan_customers,
       COUNT(CASE WHEN p.product_key IS NULL THEN 1 END) AS orphan_products,
       COUNT(CASE WHEN f.order_date IS NULL THEN 1 END) AS undated_lines
FROM gold.fact_sales f
LEFT JOIN gold.dim_date d ON d.full_date = f.order_date
LEFT JOIN gold.dim_customers c ON c.customer_key = f.customer_key
LEFT JOIN gold.dim_products p ON p.product_key = f.product_key;
