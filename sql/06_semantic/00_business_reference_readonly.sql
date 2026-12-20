/* ============================================================================
   00_business_reference_readonly.sql
   What:     Read-only queries that produce the reference numbers in
             docs/semantic/business_problem.md (section 6). The semantic model
             measures (Step 6, item 4) and the report (item 5) must return the
             same numbers. Each query is one block; run them one at a time.
   Needs:    Read access to warehouse wh_dwh_medallion (gold schema loaded by
             gold.load_gold and passed gold.check_gold).
   Run:      Fabric SQL editor or the SQL endpoint, one query at a time.
             Nothing here writes data.
   Expected: The numbers in docs/semantic/business_problem.md section 6,
             read live on 2026-12-10.
   ============================================================================ */

-- Q1. Sales, orders, lines, buyers by order year (NULL year = 19 lines with no order date)
SELECT YEAR(order_date) AS order_year,
       COUNT(DISTINCT MONTH(order_date)) AS months_with_sales,
       MIN(order_date) AS first_date,
       MAX(order_date) AS last_date,
       SUM(CAST(sales_amount AS bigint)) AS sales,
       COUNT(DISTINCT order_number) AS orders,
       COUNT(*) AS lines,
       COUNT(DISTINCT customer_key) AS buyers
FROM gold.fact_sales
GROUP BY YEAR(order_date)
ORDER BY order_year;

-- Q2. Monthly sales, orders and buyers (time visuals)
SELECT YEAR(order_date) * 100 + MONTH(order_date) AS year_month,
       SUM(CAST(sales_amount AS bigint)) AS sales,
       COUNT(DISTINCT order_number) AS orders,
       COUNT(DISTINCT customer_key) AS buyers
FROM gold.fact_sales
WHERE order_date IS NOT NULL
GROUP BY YEAR(order_date) * 100 + MONTH(order_date)
ORDER BY year_month;

-- Q3. Sales and lines by category and subcategory
SELECT p.category, p.subcategory,
       SUM(CAST(f.sales_amount AS bigint)) AS sales,
       COUNT(*) AS lines,
       COUNT(DISTINCT p.product_key) AS products_sold
FROM gold.fact_sales f
JOIN gold.dim_products p ON p.product_key = f.product_key
GROUP BY p.category, p.subcategory
ORDER BY sales DESC;

-- Q4. First and last sale date per category, sales in 2012 and 2013
SELECT p.category,
       MIN(f.order_date) AS first_sale,
       MAX(f.order_date) AS last_sale,
       SUM(CASE WHEN YEAR(f.order_date) = 2012 THEN CAST(f.sales_amount AS bigint) ELSE 0 END) AS sales_2012,
       SUM(CASE WHEN YEAR(f.order_date) = 2013 THEN CAST(f.sales_amount AS bigint) ELSE 0 END) AS sales_2013
FROM gold.fact_sales f
JOIN gold.dim_products p ON p.product_key = f.product_key
GROUP BY p.category;

-- Q5. Sales by product line
SELECT p.product_line,
       SUM(CAST(f.sales_amount AS bigint)) AS sales,
       COUNT(DISTINCT p.product_key) AS products_sold
FROM gold.fact_sales f
JOIN gold.dim_products p ON p.product_key = f.product_key
GROUP BY p.product_line
ORDER BY sales DESC;

-- Q6. Top 5 products by sales
SELECT TOP 5 p.product_name, p.category,
       SUM(CAST(f.sales_amount AS bigint)) AS sales
FROM gold.fact_sales f
JOIN gold.dim_products p ON p.product_key = f.product_key
GROUP BY p.product_name, p.category
ORDER BY sales DESC;

-- Q7. Sales, orders and buyers by country
SELECT c.country,
       SUM(CAST(f.sales_amount AS bigint)) AS sales,
       COUNT(DISTINCT f.order_number) AS orders,
       COUNT(DISTINCT f.customer_key) AS buyers
FROM gold.fact_sales f
JOIN gold.dim_customers c ON c.customer_key = f.customer_key
GROUP BY c.country
ORDER BY sales DESC;

-- Q8. Customer concentration and one-order buyers (all dates)
WITH per_customer AS (
    SELECT customer_key,
           SUM(CAST(sales_amount AS bigint)) AS sales,
           COUNT(DISTINCT order_number) AS orders
    FROM gold.fact_sales
    GROUP BY customer_key
), ranked AS (
    SELECT sales, orders,
           ROW_NUMBER() OVER (ORDER BY sales DESC, customer_key ASC) AS rn,
           COUNT(*) OVER () AS n,
           SUM(sales) OVER () AS total
    FROM per_customer
)
SELECT MAX(n) AS buyers,
       MAX(total) AS total_sales,
       SUM(CASE WHEN rn <= 10 THEN sales END) AS top_10_sales,
       SUM(CASE WHEN rn <= n * 0.01 THEN sales END) AS top_1pct_sales,
       SUM(CASE WHEN rn <= GREATEST(1, FLOOR(n * 0.2)) THEN sales END) AS top_20pct_sales,
       SUM(CASE WHEN orders = 1 THEN 1 ELSE 0 END) AS one_order_buyers,
       SUM(CASE WHEN orders = 1 THEN sales ELSE 0 END) AS one_order_sales,
       SUM(CASE WHEN orders >= 2 THEN sales END) AS repeat_buyer_sales
FROM ranked;

-- Q9. New buyers by year of first order (first order date, not create date)
WITH first_order AS (
    SELECT customer_key, MIN(order_date) AS first_order_date
    FROM gold.fact_sales
    WHERE order_date IS NOT NULL
    GROUP BY customer_key
)
SELECT YEAR(first_order_date) AS first_order_year, COUNT(*) AS new_buyers
FROM first_order
GROUP BY YEAR(first_order_date)
ORDER BY first_order_year;

-- Q11. Price change for the same product from one year to the next
--      Expected: cheaper = 0 for every pair of years
WITH product_year_price AS (
    SELECT product_key, YEAR(order_date) AS order_year, AVG(CAST(price AS float)) AS avg_price
    FROM gold.fact_sales
    WHERE order_date IS NOT NULL
    GROUP BY product_key, YEAR(order_date)
)
SELECT a.order_year AS from_year, b.order_year AS to_year,
       COUNT(*) AS same_products,
       SUM(CASE WHEN b.avg_price < a.avg_price THEN 1 ELSE 0 END) AS cheaper,
       SUM(CASE WHEN b.avg_price > a.avg_price THEN 1 ELSE 0 END) AS dearer
FROM product_year_price a
JOIN product_year_price b ON b.product_key = a.product_key AND b.order_year = a.order_year + 1
GROUP BY a.order_year, b.order_year
ORDER BY from_year;

-- Q12. Bike price range and average by year and product line
SELECT YEAR(f.order_date) AS order_year, p.product_line,
       COUNT(*) AS bike_lines,
       MIN(f.price) AS min_price, MAX(f.price) AS max_price,
       SUM(CAST(f.sales_amount AS bigint)) * 1.0 / SUM(f.quantity) AS avg_price
FROM gold.fact_sales f
JOIN gold.dim_products p ON p.product_key = f.product_key
WHERE p.category = 'Bikes' AND f.order_date IS NOT NULL
GROUP BY YEAR(f.order_date), p.product_line
ORDER BY order_year, p.product_line;

-- Q10. Data limits that shape the model
SELECT SUM(CASE WHEN f.sales_amount <> f.quantity * f.price THEN 1 ELSE 0 END) AS amount_not_qty_x_price,
       SUM(CASE WHEN f.order_date < p.start_date THEN 1 ELSE 0 END) AS lines_before_product_start,
       SUM(CASE WHEN f.order_date = p.start_date THEN 1 ELSE 0 END) AS lines_on_product_start_day,
       MIN(DATEDIFF(day, f.order_date, f.shipping_date)) AS min_ship_days,
       MAX(DATEDIFF(day, f.order_date, f.shipping_date)) AS max_ship_days,
       SUM(CASE WHEN c.country = 'n/a' THEN 1 ELSE 0 END) AS lines_country_na,
       SUM(CASE WHEN f.order_date IS NULL THEN 1 ELSE 0 END) AS lines_no_order_date,
       SUM(CASE WHEN c.gender = 'n/a' THEN 1 ELSE 0 END) AS lines_gender_na,
       SUM(CASE WHEN c.birthdate IS NULL THEN 1 ELSE 0 END) AS lines_no_birthdate,
       MIN(c.birthdate) AS min_birthdate,
       MAX(c.birthdate) AS max_birthdate
FROM gold.fact_sales f
JOIN gold.dim_customers c ON c.customer_key = f.customer_key
JOIN gold.dim_products p ON p.product_key = f.product_key;

-- Q13. Orders and sales by basket type per year. The basket type uses all
--      lines of the order; sales count each line in its own order year, so
--      year totals match Q1 (same rule as the DAX measures Basket Orders and
--      Basket Sales).
WITH order_flags AS (
    SELECT f.order_number,
           MAX(CASE WHEN p.category = 'Bikes' THEN 1 ELSE 0 END) AS has_bike,
           MAX(CASE WHEN p.category <> 'Bikes' THEN 1 ELSE 0 END) AS has_addon
    FROM gold.fact_sales f
    JOIN gold.dim_products p ON p.product_key = f.product_key
    GROUP BY f.order_number
)
SELECT YEAR(f.order_date) AS order_year,
       CASE WHEN g.has_bike = 1 AND g.has_addon = 1 THEN 'Bike + add-on'
            WHEN g.has_bike = 1 THEN 'Bike only'
            ELSE 'Add-on only' END AS basket_type,
       COUNT(DISTINCT f.order_number) AS orders,
       SUM(CAST(f.sales_amount AS bigint)) AS sales
FROM gold.fact_sales f
JOIN order_flags g ON g.order_number = f.order_number
GROUP BY YEAR(f.order_date),
         CASE WHEN g.has_bike = 1 AND g.has_addon = 1 THEN 'Bike + add-on'
              WHEN g.has_bike = 1 THEN 'Bike only'
              ELSE 'Add-on only' END
ORDER BY order_year, basket_type;

-- Q14. Sales and buyers by age band at the order date (same rule as the DAX
--      measures Age Band Sales and Age Band Buyers). DATEADD uses Feb 28
--      for a Feb 29 birthday in non-leap years. Rerun with 2013 for the
--      cross-slicer fixture (Under 35; the basket filter is scoped away).
DECLARE @age_year int = NULL;

WITH line_age AS (
    SELECT f.customer_key, f.sales_amount,
           CASE WHEN c.birthdate IS NULL OR f.order_date IS NULL THEN NULL
                ELSE DATEDIFF(year, c.birthdate, f.order_date)
                     - CASE WHEN DATEADD(year, DATEDIFF(year, c.birthdate, f.order_date), c.birthdate) > f.order_date
                            THEN 1 ELSE 0 END
           END AS age
    FROM gold.fact_sales f
    JOIN gold.dim_customers c ON c.customer_key = f.customer_key
    WHERE @age_year IS NULL OR YEAR(f.order_date) = @age_year
)
SELECT b.age_band, SUM(CAST(a.sales_amount AS bigint)) AS sales,
       COUNT(DISTINCT a.customer_key) AS buyers, COUNT(*) AS lines
FROM line_age a
JOIN gold.ref_age_band b
  ON ((a.age IS NULL OR a.age < 0 OR a.age > 120) AND b.min_age IS NULL)
  OR (a.age BETWEEN 0 AND 120 AND a.age BETWEEN b.min_age AND b.max_age)
GROUP BY b.age_band, b.age_band_order
ORDER BY b.age_band_order;

-- Q15. Additional base and time-measure test fixtures
SELECT SUM(quantity) AS units FROM gold.fact_sales;

SELECT YEAR(order_date) AS order_year,
       SUM(CAST(sales_amount AS bigint)) AS sales, COUNT(DISTINCT order_number) AS orders,
       COUNT(DISTINCT customer_key) AS buyers,
       SUM(CAST(sales_amount AS float)) / NULLIF(COUNT(DISTINCT order_number), 0) AS sales_per_order
FROM gold.fact_sales
WHERE YEAR(order_date) IN (2012, 2013)
  AND MONTH(order_date) IN (1, 3)
GROUP BY YEAR(order_date);

-- Bikes had prior-year activity but no current activity for this covered slice.
SELECT YEAR(f.order_date) AS order_year, SUM(CAST(f.sales_amount AS bigint)) AS sales,
       COUNT(DISTINCT f.order_number) AS orders
FROM gold.fact_sales f
JOIN gold.dim_products p ON p.product_key = f.product_key
WHERE p.category = 'Bikes' AND YEAR(f.order_date) IN (2013, 2014)
  AND MONTH(f.order_date) = 1 AND DAY(f.order_date) <= 28
GROUP BY YEAR(f.order_date);

-- Q16. Pareto share at 50% of buyers for Bikes in 2013.
WITH buyer_sales AS (
    SELECT f.customer_key, SUM(CAST(f.sales_amount AS bigint)) AS sales
    FROM gold.fact_sales f
    JOIN gold.dim_products p ON p.product_key = f.product_key
    WHERE f.order_date >= '2013-01-01' AND f.order_date < '2014-01-01'
      AND p.category = 'Bikes'
    GROUP BY f.customer_key
), ranked AS (
    SELECT sales, ROW_NUMBER() OVER (ORDER BY sales DESC, customer_key ASC) AS buyer_rank,
           COUNT(*) OVER () AS buyer_count
    FROM buyer_sales
)
SELECT SUM(CASE WHEN buyer_rank = 1 OR buyer_rank <= buyer_count / 2 THEN CAST(sales AS float) ELSE 0 END)
       / NULLIF(SUM(sales), 0) AS cumulative_sales_share
FROM ranked;
