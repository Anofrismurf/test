-- =====================================================================
-- Решения: sql/05_advanced.sql
-- =====================================================================

-- Задание 1.
SELECT DISTINCT o2.customer_id, c.full_name
FROM order_items oi1
JOIN orders o1 ON o1.order_id = oi1.order_id AND o1.customer_id = 1
JOIN order_items oi2 ON oi2.product_id = oi1.product_id
JOIN orders o2 ON o2.order_id = oi2.order_id AND o2.customer_id <> 1
JOIN customers c ON c.customer_id = o2.customer_id
ORDER BY o2.customer_id;

-- Задание 2.
SELECT email, COUNT(*) AS occurrences
FROM customers
GROUP BY email
HAVING COUNT(*) > 1;

-- Задание 3.
WITH ranked_customers AS (
    SELECT
        customer_id,
        email,
        ROW_NUMBER() OVER (PARTITION BY email ORDER BY customer_id) AS rn
    FROM customers
)
SELECT customer_id, email
FROM ranked_customers
WHERE rn = 1;
-- Удаление дублей (если бы они были) выглядело бы так:
-- DELETE FROM customers
-- WHERE customer_id IN (
--     SELECT customer_id FROM ranked_customers WHERE rn > 1
-- );

-- Задание 4.
WITH spending AS (
    SELECT
        o.customer_id,
        oi.product_id,
        SUM(oi.quantity * oi.unit_price) AS total_spent
    FROM orders o
    JOIN order_items oi ON oi.order_id = o.order_id
    GROUP BY o.customer_id, oi.product_id
),
ranked AS (
    SELECT
        customer_id,
        product_id,
        total_spent,
        RANK() OVER (PARTITION BY customer_id ORDER BY total_spent DESC) AS rnk
    FROM spending
)
SELECT
    r.customer_id,
    c.full_name,
    p.product_name,
    r.total_spent
FROM ranked r
JOIN customers c ON c.customer_id = r.customer_id
JOIN products p ON p.product_id = r.product_id
WHERE r.rnk = 1
ORDER BY r.customer_id;

-- Задание 5.
WITH order_totals AS (
    SELECT
        o.order_id,
        o.customer_id,
        SUM(oi.quantity * oi.unit_price) AS order_total
    FROM orders o
    JOIN order_items oi ON oi.order_id = o.order_id
    GROUP BY o.order_id, o.customer_id
)
SELECT ot.order_id, ot.customer_id, ot.order_total
FROM order_totals ot
WHERE ot.order_total > (
    SELECT AVG(ot2.order_total)
    FROM order_totals ot2
    WHERE ot2.customer_id = ot.customer_id
)
ORDER BY ot.customer_id;

-- Задание 6.
WITH customers_with_orders AS (
    SELECT DISTINCT c.customer_id, c.city
    FROM customers c
    JOIN orders o ON o.customer_id = c.customer_id
),
by_city AS (
    SELECT city, COUNT(*) AS customers_count
    FROM customers_with_orders
    GROUP BY city
)
SELECT
    city,
    customers_count,
    ROUND(
        100.0 * customers_count / SUM(customers_count) OVER (),
        2
    ) AS pct_of_all_ordering_customers
FROM by_city
ORDER BY customers_count DESC;
