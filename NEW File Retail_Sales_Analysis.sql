CREATE TABLE retail_sales (
    row_id INTEGER,
    order_id VARCHAR(50),
    order_date DATE,
    ship_date DATE,
    ship_mode VARCHAR(50),
    customer_id VARCHAR(50),
    customer_name VARCHAR(100),
    segment VARCHAR(50),
    country VARCHAR(100),
    city VARCHAR(100),
    state VARCHAR(100),
    postal_code VARCHAR(20),
    region VARCHAR(50),
    product_id VARCHAR(50),
    category VARCHAR(50),
    sub_category VARCHAR(50),
    product_name TEXT,
    sales NUMERIC(12,2)
);
SELECT *
FROM retail_sales
LIMIT 5;
	
SELECT COUNT(*)
FROM retail_sales;

SELECT column_name, data_type
FROM information_schema.columns
WHERE table_name = 'retail_sales'
ORDER BY ordinal_position;

SELECT COUNT(*) AS total_records
FROM retail_sales;

SELECT
	MIN(order_date) AS first_order,
	MAX(order_date) AS last_order,
	MIN(ship_date) AS first_shipment,
	MAX(ship_date) AS last_shipment
FROM retail_sales;

SELECT
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(AVG(sales), 2) AS average_sales,
    ROUND(MIN(sales), 2) AS minimum_sales,
    ROUND(MAX(sales), 2) AS maximum_sales
FROM retail_sales;

SELECT
    COUNT(*) FILTER (WHERE order_id IS NULL) AS missing_order_id,
    COUNT(*) FILTER (WHERE order_date IS NULL) AS missing_order_date,
    COUNT(*) FILTER (WHERE customer_id IS NULL) AS missing_customer_id,
    COUNT(*) FILTER (WHERE category IS NULL) AS missing_category,
    COUNT(*) FILTER (WHERE sales IS NULL) AS missing_sales,
    COUNT(*) FILTER (WHERE postal_code IS NULL) AS missing_postal_code
FROM retail_sales;

SELECT category, ROUND(SUM(sales), 2) AS total_revenue
FROM retail_sales
GROUP BY category
ORDER BY total_revenue DESC;

SELECT customer_id, customer_name, ROUND(SUM(sales), 2) AS valuable_customer
FROM retail_sales
GROUP BY customer_id, customer_name
ORDER BY valuable_customer DESC
LIMIT 10;

SELECT region, ROUND(SUM(sales), 2) AS total_revenue_region
FROM retail_sales
GROUP BY region
ORDER BY total_revenue_region DESC;

SELECT product_name, category, sub_category, ROUND(SUM(sales), 2) AS Highest_revenue
FROM retail_sales
GROUP BY product_name, category, sub_category
ORDER BY Highest_revenue DESC
LIMIT 10;

SELECT EXTRACT(MONTH FROM order_date) AS month_number,
		ROUND(SUM(sales), 2) AS monthly_revenue
FROM retail_sales
GROUP BY EXTRACT (MONTH FROM order_date)
ORDER BY monthly_revenue ASC;

CREATE TABLE customers AS
SELECT DISTINCT
    customer_id,
    customer_name,
    segment,
    country,
    city,
    state,
    region
FROM retail_sales;

SELECT COUNT(*) AS total_customers
FROM customers;

SELECT
    r.order_id,
    c.customer_name,
    c.segment,
    r.category,
    r.sales
FROM retail_sales r
INNER JOIN customers c
    ON r.customer_id = c.customer_id
LIMIT 10;

SELECT c.city, c.region, ROUND(SUM(sales), 2) AS city_revenue
FROM retail_sales r
INNER JOIN customers c
	ON r.customer_id = c.customer_id
GROUP BY c.city, c.region
ORDER BY city_revenue DESC
LIMIT 10;

WITH category_sales AS (
	SELECT category, SUM(sales) AS total_revenue
	FROM retail_sales
	GROUP BY category
)
SELECT category, ROUND(total_revenue, 2) AS total_revenue
FROM category_sales
WHERE total_revenue > (
	SELECT AVG(total_revenue)
	FROM category_sales
)
ORDER BY total_revenue DESC;

SELECT order_id, product_name, sales
FROM retail_sales
WHERE sales > (
	SELECT AVG(sales)
	FROM retail_sales
)
ORDER BY sales DESC
LIMIT 10;

WITH regional_category_sales AS (
	SELECT region, category, SUM(sales) AS total_sales
	FROM retail_sales
	GROUP BY region, category
)
SELECT region, category, total_sales AS revenue,
	RANK() OVER (
		PARTITION BY region
		ORDER BY total_sales DESC
) AS rank
FROM regional_category_sales
ORDER BY region, rank;