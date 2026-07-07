-- =====================================================================
-- Партиционирование в PostgreSQL: практический пример
--
-- Сценарий: таблица orders_partitioned, партиционированная по RANGE
-- (по месяцу order_date) — типичный кейс для ETL-таблиц фактов, куда
-- постоянно льются новые данные и где старые партиции можно быстро
-- удалять/архивировать (DROP PARTITION вместо дорогого DELETE).
--
-- Запуск:
--   psql -U postgres -d interview_prep -f postgresql/03_partitioning.sql
-- =====================================================================

DROP TABLE IF EXISTS orders_partitioned CASCADE;

-- Родительская (виртуальная) таблица — сама не хранит данные
CREATE TABLE orders_partitioned (
    order_id     INTEGER NOT NULL,
    customer_id  INTEGER NOT NULL,
    order_date   DATE NOT NULL,
    status       TEXT NOT NULL,
    PRIMARY KEY (order_id, order_date)   -- партиционируемый ключ обязан входить в PK
) PARTITION BY RANGE (order_date);

-- Партиции по месяцам
CREATE TABLE orders_p_2023_01 PARTITION OF orders_partitioned
    FOR VALUES FROM ('2023-01-01') TO ('2023-02-01');

CREATE TABLE orders_p_2023_02 PARTITION OF orders_partitioned
    FOR VALUES FROM ('2023-02-01') TO ('2023-03-01');

CREATE TABLE orders_p_2023_03 PARTITION OF orders_partitioned
    FOR VALUES FROM ('2023-03-01') TO ('2023-04-01');

CREATE TABLE orders_p_2023_04 PARTITION OF orders_partitioned
    FOR VALUES FROM ('2023-04-01') TO ('2023-05-01');

CREATE TABLE orders_p_2023_05 PARTITION OF orders_partitioned
    FOR VALUES FROM ('2023-05-01') TO ('2023-06-01');

CREATE TABLE orders_p_2023_06 PARTITION OF orders_partitioned
    FOR VALUES FROM ('2023-06-01') TO ('2023-07-01');

CREATE TABLE orders_p_2023_07 PARTITION OF orders_partitioned
    FOR VALUES FROM ('2023-07-01') TO ('2023-08-01');

-- "Резервная" партиция для всего, что не попало в явные диапазоны
-- (в проде лучше явно готовить партиции заранее, DEFAULT — страховка)
CREATE TABLE orders_p_default PARTITION OF orders_partitioned DEFAULT;

-- Индекс создаётся один раз на родителе — Postgres автоматически создаёт
-- такой же индекс на каждой существующей и будущей партиции
CREATE INDEX idx_orders_part_customer ON orders_partitioned (customer_id);

-- Заполняем данными из обычной таблицы orders (см. sql/schema.sql)
INSERT INTO orders_partitioned (order_id, customer_id, order_date, status)
SELECT order_id, customer_id, order_date, status FROM orders;

-- Проверка: Postgres должен обратиться только к одной партиции
-- (partition pruning) — смотри "Seq Scan on orders_p_2023_03" в плане,
-- а не сканирование всех партиций.
EXPLAIN ANALYZE
SELECT * FROM orders_partitioned WHERE order_date = '2023-03-01';

-- Сколько строк физически лежит в каждой партиции
SELECT
    tableoid::regclass AS partition_name,
    COUNT(*)           AS rows_count
FROM orders_partitioned
GROUP BY tableoid
ORDER BY partition_name;

-- "Архивация" старых данных — вместо медленного DELETE просто отключаем
-- партицию от родителя (мгновенная операция) и, при необходимости, удаляем:
-- ALTER TABLE orders_partitioned DETACH PARTITION orders_p_2023_01;
-- DROP TABLE orders_p_2023_01;

-- =====================================================================
-- Что важно проговорить на собеседовании:
--  * Партиционирование не ускоряет точечный поиск по индексу магическим
--    образом — выигрыш в основном от partition pruning (планировщик сразу
--    отбрасывает ненужные партиции) и от возможности мгновенно удалять/
--    архивировать целые партиции вместо построчного DELETE.
--  * Ключ партиционирования обязан быть частью PRIMARY KEY/UNIQUE
--    constraint.
--  * Способы: RANGE (даты, числовые диапазоны), LIST (дискретные значения,
--    например регион), HASH (равномерное распределение без естественного
--    ключа диапазона).
--  * Нужно предусмотреть автоматизацию создания будущих партиций
--    (например, через pg_partman или таск в Airflow), иначе новые данные
--    будут падать в DEFAULT-партицию.
-- =====================================================================
