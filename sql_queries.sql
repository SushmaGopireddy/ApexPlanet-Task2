-- 1. Top 5 products by total revenue

SELECT product,
       SUM(total_sales) AS total_revenue
FROM your_table_name
GROUP BY product
ORDER BY total_revenue DESC
LIMIT 5;


-- 2. Total revenue by product category

SELECT category,
       SUM(total_sales) AS total_revenue
FROM your_table_name
GROUP BY category
ORDER BY total_revenue DESC;


-- 3. Top cities by total sales

SELECT city,
       SUM(total_sales) AS total_sales
FROM your_table_name
GROUP BY city
ORDER BY total_sales DESC;


-- 4. Average order value by category

SELECT category,
       AVG(total_sales) AS average_order_value
FROM your_table_name
GROUP BY category
ORDER BY average_order_value DESC;


-- 5. Top 10 customers by spending

SELECT customer_name,
       SUM(total_sales) AS total_spent
FROM your_table_name
GROUP BY customer_name
ORDER BY total_spent DESC
LIMIT 10;


-- 6. Monthly sales trend

SELECT MONTH(order_date) AS month,
       SUM(total_sales) AS monthly_sales
FROM your_table_name
GROUP BY MONTH(order_date)
ORDER BY month;


-- 7. Total quantity sold by product

SELECT product,
       SUM(quantity) AS total_quantity
FROM your_table_name
GROUP BY product
ORDER BY total_quantity DESC;