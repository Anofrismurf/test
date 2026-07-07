-- =====================================================================
-- Решения: sql/01_basics.sql
-- =====================================================================

-- Задание 1.
SELECT full_name, email
FROM customers
WHERE city = 'Москва'
ORDER BY signup_date DESC;

-- Задание 2.
SELECT product_name, price
FROM products
WHERE price > 10000
ORDER BY price DESC;

-- Задание 3.
SELECT
    o.order_id,
    o.order_date,
    c.full_name,
    o.status
FROM orders o
INNER JOIN customers c ON c.customer_id = o.customer_id
ORDER BY o.order_date;

-- Задание 4.
SELECT c.customer_id, c.full_name
FROM customers c
LEFT JOIN orders o ON o.customer_id = c.customer_id
WHERE o.order_id IS NULL;
-- В тестовых данных заказ есть у всех клиентов, поэтому результат будет
-- пустым — это нормально, важно, чтобы сам запрос был написан верно.
-- Полный вариант "клиент + количество заказов" — см. sql/solutions/02_aggregations_solutions.sql

-- Задание 5.
SELECT
    p.product_name,
    cat.category_name
FROM products p
LEFT JOIN categories cat ON cat.category_id = p.category_id
ORDER BY p.product_name;

-- Задание 6.
-- Вариант A: LEFT JOIN + IS NULL
SELECT p.product_id, p.product_name
FROM products p
LEFT JOIN order_items oi ON oi.product_id = p.product_id
WHERE oi.order_item_id IS NULL;

-- Вариант B: NOT EXISTS (обычно предпочтительнее по производительности и читаемости)
SELECT p.product_id, p.product_name
FROM products p
WHERE NOT EXISTS (
    SELECT 1 FROM order_items oi WHERE oi.product_id = p.product_id
);

-- Задание 7.
SELECT
    p.product_name,
    p.price,
    cat.category_name
FROM products p
JOIN categories cat ON cat.category_id = p.category_id
ORDER BY p.price DESC
LIMIT 5;
