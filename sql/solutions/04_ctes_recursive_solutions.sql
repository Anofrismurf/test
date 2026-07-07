-- =====================================================================
-- Решения: sql/04_ctes_recursive.sql
-- =====================================================================

-- Задание 1.
WITH order_totals AS (
    SELECT
        o.order_id,
        o.customer_id,
        SUM(oi.quantity * oi.unit_price) AS order_total
    FROM orders o
    JOIN order_items oi ON oi.order_id = o.order_id
    GROUP BY o.order_id, o.customer_id
),
avg_total AS (
    SELECT AVG(order_total) AS avg_order_total FROM order_totals
)
SELECT ot.order_id, ot.customer_id, ot.order_total
FROM order_totals ot, avg_total a
WHERE ot.order_total > a.avg_order_total
ORDER BY ot.order_total DESC;

-- Задание 2.
WITH RECURSIVE org_chart AS (
    -- база рекурсии: топ-менеджер(ы)
    SELECT
        employee_id,
        full_name,
        manager_id,
        "position",
        0 AS level
    FROM employees
    WHERE manager_id IS NULL

    UNION ALL

    -- рекурсивный шаг: подчинённые предыдущего уровня
    SELECT
        e.employee_id,
        e.full_name,
        e.manager_id,
        e."position",
        oc.level + 1
    FROM employees e
    JOIN org_chart oc ON e.manager_id = oc.employee_id
)
SELECT employee_id, full_name, "position", level
FROM org_chart
ORDER BY level, full_name;

-- Задание 3.
WITH RECURSIVE org_chart AS (
    SELECT
        employee_id,
        manager_id,
        full_name::TEXT AS path
    FROM employees
    WHERE manager_id IS NULL

    UNION ALL

    SELECT
        e.employee_id,
        e.manager_id,
        oc.path || ' > ' || e.full_name
    FROM employees e
    JOIN org_chart oc ON e.manager_id = oc.employee_id
)
SELECT employee_id, path
FROM org_chart
ORDER BY path;

-- Задание 4.
WITH RECURSIVE category_paths AS (
    SELECT
        category_id,
        parent_id,
        category_name::TEXT AS path
    FROM categories
    WHERE parent_id IS NULL

    UNION ALL

    SELECT
        c.category_id,
        c.parent_id,
        cp.path || ' > ' || c.category_name
    FROM categories c
    JOIN category_paths cp ON c.parent_id = cp.category_id
)
SELECT category_id, path
FROM category_paths
ORDER BY path;

-- Задание 5.
WITH RECURSIVE subordinates AS (
    SELECT employee_id, full_name, manager_id
    FROM employees
    WHERE full_name = 'Николай Волков'

    UNION ALL

    SELECT e.employee_id, e.full_name, e.manager_id
    FROM employees e
    JOIN subordinates s ON e.manager_id = s.employee_id
)
SELECT employee_id, full_name
FROM subordinates
WHERE full_name <> 'Николай Волков';  -- сам себя не включаем
