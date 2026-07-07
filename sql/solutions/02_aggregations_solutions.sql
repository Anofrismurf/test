-- =====================================================================
-- Решения: sql/02_aggregations.sql
-- =====================================================================

-- Задание 1.
SELECT
    o.status,
    COUNT(DISTINCT o.order_id)              AS orders_count,
    SUM(oi.quantity * oi.unit_price)        AS total_revenue
FROM orders o
JOIN order_items oi ON oi.order_id = o.order_id
GROUP BY o.status;

-- Задание 2.
SELECT
    c.customer_id,
    c.full_name,
    COUNT(DISTINCT o.order_id)                          AS orders_count,
    COALESCE(SUM(oi.quantity * oi.unit_price), 0)       AS total_spent
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
LEFT JOIN order_items oi ON oi.order_id = o.order_id
GROUP BY c.customer_id, c.full_name
ORDER BY total_spent DESC;

-- Задание 3.
SELECT
    c.customer_id,
    c.full_name,
    COUNT(o.order_id) AS orders_count
FROM customers c
JOIN orders o ON o.customer_id = c.customer_id
GROUP BY c.customer_id, c.full_name
HAVING COUNT(o.order_id) > 2;

-- Задание 4.
SELECT
    cat.category_name,
    SUM(oi.quantity * oi.unit_price) AS revenue
FROM order_items oi
JOIN orders o ON o.order_id = oi.order_id
JOIN products p ON p.product_id = oi.product_id
JOIN categories cat ON cat.category_id = p.category_id
WHERE o.status = 'completed'
GROUP BY cat.category_name
ORDER BY revenue DESC;

-- Задание 5.
SELECT AVG(order_total) AS average_order_value
FROM (
    SELECT
        o.order_id,
        SUM(oi.quantity * oi.unit_price) AS order_total
    FROM orders o
    JOIN order_items oi ON oi.order_id = o.order_id
    WHERE o.status = 'completed'
    GROUP BY o.order_id
) AS per_order;

-- Задание 6.
SELECT
    TO_CHAR(o.order_date, 'YYYY-MM') AS month,
    COUNT(*)                          AS completed_orders
FROM orders o
WHERE o.status = 'completed'
GROUP BY month
ORDER BY month;

-- Задание 7.
SELECT
    p.product_id,
    p.product_name,
    SUM(oi.quantity * oi.unit_price) AS total_sales
FROM order_items oi
JOIN orders o ON o.order_id = oi.order_id
JOIN products p ON p.product_id = oi.product_id
WHERE o.status = 'completed'
GROUP BY p.product_id, p.product_name
HAVING SUM(oi.quantity * oi.unit_price) > 50000
ORDER BY total_sales DESC;
