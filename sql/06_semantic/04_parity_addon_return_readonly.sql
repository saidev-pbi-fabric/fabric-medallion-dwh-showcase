/*
   What: Compare DAX add-on cohort metrics with SQL over the same buyer selection.
   Needs: Read access to gold.fact_sales and gold.dim_products.
   Run: Execute in the Warehouse. Set @selection_year or @selection_category
        to match a DAX slice. NULL means all values for that filter.
   Expected: Cohort size, returned count and rate, plus a customer key for a
             populated cohort with no returns (NULL if none in the selection).
*/
DECLARE @selection_year int = NULL;
DECLARE @selection_category varchar(100) = NULL;

WITH selected_buyers AS (
    SELECT DISTINCT f.customer_key
    FROM gold.fact_sales f
    JOIN gold.dim_products p ON p.product_key = f.product_key
    WHERE (@selection_year IS NULL OR YEAR(f.order_date) = @selection_year)
      AND (@selection_category IS NULL OR p.category = @selection_category)
), buyer_dates AS (
    SELECT f.customer_key,
           MIN(CASE WHEN p.category IN ('Accessories', 'Clothing')
                    THEN f.order_date END) AS first_addon,
           MAX(f.order_date) AS last_order
    FROM gold.fact_sales f
    JOIN selected_buyers b ON b.customer_key = f.customer_key
    JOIN gold.dim_products p ON p.product_key = f.product_key
    WHERE f.order_date IS NOT NULL
    GROUP BY f.customer_key
)
SELECT NULLIF(COUNT(*), 0) AS addon_buyers,
       NULLIF(COUNT(CASE WHEN last_order > first_addon THEN 1 END), 0) AS addon_buyers_returned,
       CAST(COUNT(CASE WHEN last_order > first_addon THEN 1 END) AS decimal(18, 8))
           / NULLIF(COUNT(*), 0) AS addon_return_rate,
       MIN(CASE WHEN last_order = first_addon THEN customer_key END) AS no_return_customer_key
FROM buyer_dates
WHERE first_addon IS NOT NULL;
