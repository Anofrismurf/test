-- =====================================================================
-- Решения: sql/03_window_functions.sql
-- =====================================================================

-- Задание 1.
SELECT
    o.customer_id,
    o.order_id,
    o.order_date,
    ROW_NUMBER() OVER (
        PARTITION BY o.customer_id
        ORDER BY o.order_date
    ) AS order_seq_number
FROM orders o
ORDER BY o.customer_id, order_seq_number;

-- Задание 2.
SELECT
    cat.category_name,
    p.product_name,
    p.price,
    RANK() OVER (
        PARTITION BY p.category_id
        ORDER BY p.price DESC
    ) AS price_rank_in_category
FROM products p
JOIN categories cat ON cat.category_id = p.category_id
ORDER BY cat.category_name, price_rank_in_category;

-- Задание 3.
WITH order_totals AS (
    SELECT
        o.customer_id,
        o.order_id,
        o.order_date,
        SUM(oi.quantity * oi.unit_price) AS order_total
    FROM orders o
    JOIN order_items oi ON oi.order_id = o.order_id
    GROUP BY o.customer_id, o.order_id, o.order_date
)
SELECT
    customer_id,
    order_id,
    order_date,
    order_total,
    LAG(order_total) OVER (
        PARTITION BY customer_id ORDER BY order_date
    ) AS previous_order_total,
    order_total - LAG(order_total) OVER (
        PARTITION BY customer_id ORDER BY order_date
    ) AS diff_from_previous
FROM order_totals
ORDER BY customer_id, order_date;

-- Задание 4.
WITH order_totals AS (
    SELECT
        o.order_id,
        o.order_date,
        SUM(oi.quantity * oi.unit_price) AS order_total
    FROM orders o
    JOIN order_items oi ON oi.order_id = o.order_id
    WHERE o.status = 'completed'
    GROUP BY o.order_id, o.order_date
)
SELECT
    order_id,
    order_date,
    order_total,
    SUM(order_total) OVER (
        ORDER BY order_date, order_id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS running_total
FROM order_totals
ORDER BY order_date, order_id;

-- Задание 5.
SELECT
    p.product_name,
    cat.category_name,
    p.price,
    AVG(p.price) OVER (PARTITION BY p.category_id) AS avg_price_in_category,
    p.price - AVG(p.price) OVER (PARTITION BY p.category_id) AS diff_from_avg
FROM products p
JOIN categories cat ON cat.category_id = p.category_id
ORDER BY cat.category_name, p.price DESC;

-- Задание 6.
WITH ranked_products AS (
    SELECT
        p.product_name,
        cat.category_name,
        p.price,
        DENSE_RANK() OVER (
            PARTITION BY p.category_id ORDER BY p.price DESC
        ) AS rnk
    FROM products p
    JOIN categories cat ON cat.category_id = p.category_id
)
SELECT category_name, product_name, price
FROM ranked_products
WHERE rnk <= 2
ORDER BY category_name, price DESC;

-- Задание 7.
-- Вариант через оконные функции FIRST_VALUE/LAST_VALUE (с полным фреймом окна):
SELECT DISTINCT
    customer_id,
    FIRST_VALUE(order_date) OVER (
        PARTITION BY customer_id ORDER BY order_date
    ) AS first_order_date,
    LAST_VALUE(order_date) OVER (
        PARTITION BY customer_id ORDER BY order_date
        RANGE BETWEEN UNBOUNDED PRECEDING AND UNBOUNDED FOLLOWING
    ) AS last_order_date
FROM orders
ORDER BY customer_id;

-- Простая и обычно предпочтительная альтернатива для этого конкретного
-- запроса — агрегатные функции без окна:
-- SELECT customer_id, MIN(order_date) AS first_order_date, MAX(order_date) AS last_order_date
-- FROM orders GROUP BY customer_id;
