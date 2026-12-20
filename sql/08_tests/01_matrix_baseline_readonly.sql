/*
Purpose: Independent gold-table baselines for eight Step 8 measures in three filter states.
Prerequisites: Pinned gold snapshot and matching refreshed model; verify the date and relationship
integrity and comparison assumptions in the accompanying notes before using results.
Run: Execute all three SELECT statements in a Fabric Warehouse SQL query window against that snapshot.
Expected output: Three result sets, each one row with its state and eight unrounded measure values.
*/
SELECT 'A' AS state,
       cur.sales AS sales,
       cur.orders AS orders,
       cur.buyers AS buyers,
       CAST(cur.sales AS decimal(28, 6)) / NULLIF(cur.orders, 0) AS sales_per_order,
       CASE WHEN coverage.first_sale IS NOT NULL AND dates.first_selected IS NOT NULL
                 AND DATEADD(year, -1, dates.first_selected) >= coverage.first_sale
                 AND dates.last_selected <= coverage.last_sale AND cur.sales IS NOT NULL
            THEN (CAST(cur.sales AS decimal(28, 6)) - prev.sales) / NULLIF(prev.sales, 0) END AS sales_yoy_pct,
       CASE WHEN coverage.first_sale IS NOT NULL AND dates.first_selected IS NOT NULL
                 AND DATEADD(year, -1, dates.first_selected) >= coverage.first_sale
                 AND dates.last_selected <= coverage.last_sale AND cur.orders IS NOT NULL
            THEN (CAST(cur.orders AS decimal(28, 6)) - prev.orders) / NULLIF(prev.orders, 0) END AS orders_yoy_pct,
       CASE WHEN coverage.first_sale IS NOT NULL AND dates.first_selected IS NOT NULL
                 AND DATEADD(year, -1, dates.first_selected) >= coverage.first_sale
                 AND dates.last_selected <= coverage.last_sale AND cur.buyers IS NOT NULL
            THEN (CAST(cur.buyers AS decimal(28, 6)) - prev.buyers) / NULLIF(prev.buyers, 0) END AS buyers_yoy_pct,
       CASE WHEN coverage.first_sale IS NOT NULL AND dates.first_selected IS NOT NULL
                 AND DATEADD(year, -1, dates.first_selected) >= coverage.first_sale
                 AND dates.last_selected <= coverage.last_sale
                 AND cur.sales IS NOT NULL AND cur.orders > 0 AND prev.sales IS NOT NULL AND prev.orders > 0
            THEN ((CAST(cur.sales AS decimal(28, 6)) / cur.orders) - (CAST(prev.sales AS decimal(28, 6)) / prev.orders))
                 / NULLIF(CAST(prev.sales AS decimal(28, 6)) / prev.orders, 0) END AS sales_per_order_yoy_pct
FROM (SELECT MIN(order_date) AS first_sale, MAX(order_date) AS last_sale FROM gold.fact_sales) AS coverage
CROSS JOIN (SELECT MIN(full_date) AS first_selected, MAX(full_date) AS last_selected
            FROM gold.dim_date WHERE [year] = 2013) AS dates
CROSS JOIN (
    SELECT SUM(CAST(f.sales_amount AS bigint)) AS sales,
           CASE WHEN COUNT_BIG(*) = 0 THEN NULL ELSE
               COUNT_BIG(DISTINCT f.order_number) + CASE WHEN COUNT_BIG(*) > COUNT_BIG(f.order_number) THEN 1 ELSE 0 END END AS orders,
           CASE WHEN COUNT_BIG(*) = 0 THEN NULL ELSE
               COUNT_BIG(DISTINCT f.customer_key) + CASE WHEN COUNT_BIG(*) > COUNT_BIG(f.customer_key) THEN 1 ELSE 0 END END AS buyers
    FROM gold.fact_sales AS f
    INNER JOIN gold.dim_date AS d ON d.full_date = f.order_date
    
    WHERE d.[year] = 2013 
) AS cur
CROSS JOIN (
    SELECT SUM(CAST(f.sales_amount AS bigint)) AS sales,
           CASE WHEN COUNT_BIG(*) = 0 THEN NULL ELSE
               COUNT_BIG(DISTINCT f.order_number) + CASE WHEN COUNT_BIG(*) > COUNT_BIG(f.order_number) THEN 1 ELSE 0 END END AS orders,
           CASE WHEN COUNT_BIG(*) = 0 THEN NULL ELSE
               COUNT_BIG(DISTINCT f.customer_key) + CASE WHEN COUNT_BIG(*) > COUNT_BIG(f.customer_key) THEN 1 ELSE 0 END END AS buyers
    FROM gold.fact_sales AS f
    INNER JOIN gold.dim_date AS d ON d.full_date = f.order_date
    
    WHERE d.[year] = 2012 
) AS prev;

SELECT 'B' AS state,
       cur.sales AS sales,
       cur.orders AS orders,
       cur.buyers AS buyers,
       CAST(cur.sales AS decimal(28, 6)) / NULLIF(cur.orders, 0) AS sales_per_order,
       CASE WHEN coverage.first_sale IS NOT NULL AND dates.first_selected IS NOT NULL
                 AND DATEADD(year, -1, dates.first_selected) >= coverage.first_sale
                 AND dates.last_selected <= coverage.last_sale AND cur.sales IS NOT NULL
            THEN (CAST(cur.sales AS decimal(28, 6)) - prev.sales) / NULLIF(prev.sales, 0) END AS sales_yoy_pct,
       CASE WHEN coverage.first_sale IS NOT NULL AND dates.first_selected IS NOT NULL
                 AND DATEADD(year, -1, dates.first_selected) >= coverage.first_sale
                 AND dates.last_selected <= coverage.last_sale AND cur.orders IS NOT NULL
            THEN (CAST(cur.orders AS decimal(28, 6)) - prev.orders) / NULLIF(prev.orders, 0) END AS orders_yoy_pct,
       CASE WHEN coverage.first_sale IS NOT NULL AND dates.first_selected IS NOT NULL
                 AND DATEADD(year, -1, dates.first_selected) >= coverage.first_sale
                 AND dates.last_selected <= coverage.last_sale AND cur.buyers IS NOT NULL
            THEN (CAST(cur.buyers AS decimal(28, 6)) - prev.buyers) / NULLIF(prev.buyers, 0) END AS buyers_yoy_pct,
       CASE WHEN coverage.first_sale IS NOT NULL AND dates.first_selected IS NOT NULL
                 AND DATEADD(year, -1, dates.first_selected) >= coverage.first_sale
                 AND dates.last_selected <= coverage.last_sale
                 AND cur.sales IS NOT NULL AND cur.orders > 0 AND prev.sales IS NOT NULL AND prev.orders > 0
            THEN ((CAST(cur.sales AS decimal(28, 6)) / cur.orders) - (CAST(prev.sales AS decimal(28, 6)) / prev.orders))
                 / NULLIF(CAST(prev.sales AS decimal(28, 6)) / prev.orders, 0) END AS sales_per_order_yoy_pct
FROM (SELECT MIN(order_date) AS first_sale, MAX(order_date) AS last_sale FROM gold.fact_sales) AS coverage
CROSS JOIN (SELECT MIN(full_date) AS first_selected, MAX(full_date) AS last_selected
            FROM gold.dim_date WHERE [year] = 2012) AS dates
CROSS JOIN (
    SELECT SUM(CAST(f.sales_amount AS bigint)) AS sales,
           CASE WHEN COUNT_BIG(*) = 0 THEN NULL ELSE
               COUNT_BIG(DISTINCT f.order_number) + CASE WHEN COUNT_BIG(*) > COUNT_BIG(f.order_number) THEN 1 ELSE 0 END END AS orders,
           CASE WHEN COUNT_BIG(*) = 0 THEN NULL ELSE
               COUNT_BIG(DISTINCT f.customer_key) + CASE WHEN COUNT_BIG(*) > COUNT_BIG(f.customer_key) THEN 1 ELSE 0 END END AS buyers
    FROM gold.fact_sales AS f
    INNER JOIN gold.dim_date AS d ON d.full_date = f.order_date
    
    WHERE d.[year] = 2012 
) AS cur
CROSS JOIN (
    SELECT SUM(CAST(f.sales_amount AS bigint)) AS sales,
           CASE WHEN COUNT_BIG(*) = 0 THEN NULL ELSE
               COUNT_BIG(DISTINCT f.order_number) + CASE WHEN COUNT_BIG(*) > COUNT_BIG(f.order_number) THEN 1 ELSE 0 END END AS orders,
           CASE WHEN COUNT_BIG(*) = 0 THEN NULL ELSE
               COUNT_BIG(DISTINCT f.customer_key) + CASE WHEN COUNT_BIG(*) > COUNT_BIG(f.customer_key) THEN 1 ELSE 0 END END AS buyers
    FROM gold.fact_sales AS f
    INNER JOIN gold.dim_date AS d ON d.full_date = f.order_date
    
    WHERE d.[year] = 2011 
) AS prev;

SELECT 'C' AS state,
       cur.sales AS sales,
       cur.orders AS orders,
       cur.buyers AS buyers,
       CAST(cur.sales AS decimal(28, 6)) / NULLIF(cur.orders, 0) AS sales_per_order,
       CASE WHEN coverage.first_sale IS NOT NULL AND dates.first_selected IS NOT NULL
                 AND DATEADD(year, -1, dates.first_selected) >= coverage.first_sale
                 AND dates.last_selected <= coverage.last_sale AND cur.sales IS NOT NULL
            THEN (CAST(cur.sales AS decimal(28, 6)) - prev.sales) / NULLIF(prev.sales, 0) END AS sales_yoy_pct,
       CASE WHEN coverage.first_sale IS NOT NULL AND dates.first_selected IS NOT NULL
                 AND DATEADD(year, -1, dates.first_selected) >= coverage.first_sale
                 AND dates.last_selected <= coverage.last_sale AND cur.orders IS NOT NULL
            THEN (CAST(cur.orders AS decimal(28, 6)) - prev.orders) / NULLIF(prev.orders, 0) END AS orders_yoy_pct,
       CASE WHEN coverage.first_sale IS NOT NULL AND dates.first_selected IS NOT NULL
                 AND DATEADD(year, -1, dates.first_selected) >= coverage.first_sale
                 AND dates.last_selected <= coverage.last_sale AND cur.buyers IS NOT NULL
            THEN (CAST(cur.buyers AS decimal(28, 6)) - prev.buyers) / NULLIF(prev.buyers, 0) END AS buyers_yoy_pct,
       CASE WHEN coverage.first_sale IS NOT NULL AND dates.first_selected IS NOT NULL
                 AND DATEADD(year, -1, dates.first_selected) >= coverage.first_sale
                 AND dates.last_selected <= coverage.last_sale
                 AND cur.sales IS NOT NULL AND cur.orders > 0 AND prev.sales IS NOT NULL AND prev.orders > 0
            THEN ((CAST(cur.sales AS decimal(28, 6)) / cur.orders) - (CAST(prev.sales AS decimal(28, 6)) / prev.orders))
                 / NULLIF(CAST(prev.sales AS decimal(28, 6)) / prev.orders, 0) END AS sales_per_order_yoy_pct
FROM (SELECT MIN(order_date) AS first_sale, MAX(order_date) AS last_sale FROM gold.fact_sales) AS coverage
CROSS JOIN (SELECT MIN(full_date) AS first_selected, MAX(full_date) AS last_selected
            FROM gold.dim_date WHERE [year] = 2013) AS dates
CROSS JOIN (
    SELECT SUM(CAST(f.sales_amount AS bigint)) AS sales,
           CASE WHEN COUNT_BIG(*) = 0 THEN NULL ELSE
               COUNT_BIG(DISTINCT f.order_number) + CASE WHEN COUNT_BIG(*) > COUNT_BIG(f.order_number) THEN 1 ELSE 0 END END AS orders,
           CASE WHEN COUNT_BIG(*) = 0 THEN NULL ELSE
               COUNT_BIG(DISTINCT f.customer_key) + CASE WHEN COUNT_BIG(*) > COUNT_BIG(f.customer_key) THEN 1 ELSE 0 END END AS buyers
    FROM gold.fact_sales AS f
    INNER JOIN gold.dim_date AS d ON d.full_date = f.order_date
    INNER JOIN gold.dim_customers AS c ON c.customer_key = f.customer_key
    WHERE d.[year] = 2013 AND c.country = 'United States'
) AS cur
CROSS JOIN (
    SELECT SUM(CAST(f.sales_amount AS bigint)) AS sales,
           CASE WHEN COUNT_BIG(*) = 0 THEN NULL ELSE
               COUNT_BIG(DISTINCT f.order_number) + CASE WHEN COUNT_BIG(*) > COUNT_BIG(f.order_number) THEN 1 ELSE 0 END END AS orders,
           CASE WHEN COUNT_BIG(*) = 0 THEN NULL ELSE
               COUNT_BIG(DISTINCT f.customer_key) + CASE WHEN COUNT_BIG(*) > COUNT_BIG(f.customer_key) THEN 1 ELSE 0 END END AS buyers
    FROM gold.fact_sales AS f
    INNER JOIN gold.dim_date AS d ON d.full_date = f.order_date
    INNER JOIN gold.dim_customers AS c ON c.customer_key = f.customer_key
    WHERE d.[year] = 2012 AND c.country = 'United States'
) AS prev;
