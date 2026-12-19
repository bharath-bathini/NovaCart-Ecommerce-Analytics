
-- =====================================================
-- PROJECT: NovaCart E-Commerce Analytics
-- FILE: 03_aggregation_groupby.sql
-- PURPOSE: Aggregations, GROUP BY, HAVING and CASE
-- =====================================================

USE novacart;

-- 1. Count all customers
SELECT COUNT(*) AS total_customers
FROM customers;

-- 2. Calculate total units sold
SELECT SUM(quantity) AS total_units_sold
FROM orders;

-- 3. Calculate average quantity per order row
SELECT ROUND(AVG(quantity), 4) AS average_quantity
FROM orders;

-- 4. Find minimum and maximum quantities
SELECT
    MIN(quantity) AS minimum_quantity,
    MAX(quantity) AS maximum_quantity
FROM orders;

-- 5. Count customers in each region
SELECT
    region,
    COUNT(*) AS customer_count
FROM customers
GROUP BY region
ORDER BY customer_count DESC;

-- 6. Calculate units sold by payment method
SELECT
    payment_method,
    SUM(quantity) AS total_units
FROM orders
GROUP BY payment_method
ORDER BY total_units DESC;

-- 7. Find average quantity by payment method
SELECT
    payment_method,
    ROUND(AVG(quantity), 4) AS average_quantity
FROM orders
GROUP BY payment_method
ORDER BY average_quantity DESC;

-- 8. Use HAVING to keep groups with average quantity above 3.01
SELECT
    payment_method,
    ROUND(AVG(quantity), 4) AS average_quantity
FROM orders
GROUP BY payment_method
HAVING AVG(quantity) > 3.01;

-- 9. Filter rows first, then group and filter groups
SELECT
    payment_method,
    SUM(quantity) AS total_quantity
FROM orders
WHERE quantity > 2
GROUP BY payment_method
HAVING SUM(quantity) > 20000
ORDER BY total_quantity DESC;

-- 10. Classify customers using the same five age bands as Python EDA
SELECT
    customer_id,
    customer_name,
    age,
    CASE
        WHEN age BETWEEN 18 AND 24 THEN '18-24'
        WHEN age BETWEEN 25 AND 34 THEN '25-34'
        WHEN age BETWEEN 35 AND 44 THEN '35-44'
        WHEN age BETWEEN 45 AND 54 THEN '45-54'
        WHEN age BETWEEN 55 AND 65 THEN '55-65'
        ELSE 'Unknown'
    END AS age_group
FROM customers
LIMIT 10;

-- 11. Count customers in each age group
SELECT
    CASE
        WHEN age BETWEEN 18 AND 24 THEN '18-24'
        WHEN age BETWEEN 25 AND 34 THEN '25-34'
        WHEN age BETWEEN 35 AND 44 THEN '35-44'
        WHEN age BETWEEN 45 AND 54 THEN '45-54'
        WHEN age BETWEEN 55 AND 65 THEN '55-65'
        ELSE 'Unknown'
    END AS age_group,
    COUNT(*) AS customer_count
FROM customers
GROUP BY age_group
ORDER BY MIN(age);
