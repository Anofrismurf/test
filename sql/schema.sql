-- =====================================================================
-- Схема и тестовые данные: упрощённый интернет-магазин.
-- Используется во всех заданиях sql/01_*.sql ... sql/05_*.sql
--
-- Запуск:
--   psql -U postgres -d interview_prep -f sql/schema.sql
-- =====================================================================

DROP TABLE IF EXISTS order_items CASCADE;
DROP TABLE IF EXISTS orders CASCADE;
DROP TABLE IF EXISTS products CASCADE;
DROP TABLE IF EXISTS categories CASCADE;
DROP TABLE IF EXISTS customers CASCADE;
DROP TABLE IF EXISTS employees CASCADE;

-- ---------------------------------------------------------------------
-- Клиенты
-- ---------------------------------------------------------------------
CREATE TABLE customers (
    customer_id   SERIAL PRIMARY KEY,
    full_name     TEXT NOT NULL,
    email         TEXT NOT NULL UNIQUE,
    city          TEXT NOT NULL,
    signup_date   DATE NOT NULL
);

-- ---------------------------------------------------------------------
-- Категории товаров (самоссылка для примера иерархии, не обязательно
-- использовать во всех заданиях)
-- ---------------------------------------------------------------------
CREATE TABLE categories (
    category_id    SERIAL PRIMARY KEY,
    category_name  TEXT NOT NULL,
    parent_id      INTEGER REFERENCES categories(category_id)
);

-- ---------------------------------------------------------------------
-- Товары
-- ---------------------------------------------------------------------
CREATE TABLE products (
    product_id    SERIAL PRIMARY KEY,
    product_name  TEXT NOT NULL,
    category_id   INTEGER NOT NULL REFERENCES categories(category_id),
    price         NUMERIC(10, 2) NOT NULL CHECK (price >= 0)
);

-- ---------------------------------------------------------------------
-- Заказы
-- ---------------------------------------------------------------------
CREATE TABLE orders (
    order_id      SERIAL PRIMARY KEY,
    customer_id   INTEGER NOT NULL REFERENCES customers(customer_id),
    order_date    DATE NOT NULL,
    status        TEXT NOT NULL CHECK (status IN ('completed', 'cancelled', 'pending'))
);

-- ---------------------------------------------------------------------
-- Позиции заказа
-- ---------------------------------------------------------------------
CREATE TABLE order_items (
    order_item_id  SERIAL PRIMARY KEY,
    order_id       INTEGER NOT NULL REFERENCES orders(order_id),
    product_id     INTEGER NOT NULL REFERENCES products(product_id),
    quantity       INTEGER NOT NULL CHECK (quantity > 0),
    unit_price     NUMERIC(10, 2) NOT NULL CHECK (unit_price >= 0)
);

-- ---------------------------------------------------------------------
-- Сотрудники (для заданий на рекурсивные CTE — организационная иерархия)
-- ---------------------------------------------------------------------
CREATE TABLE employees (
    employee_id   SERIAL PRIMARY KEY,
    full_name     TEXT NOT NULL,
    manager_id    INTEGER REFERENCES employees(employee_id),
    position      TEXT NOT NULL
);

-- =====================================================================
-- Тестовые данные
-- =====================================================================

INSERT INTO customers (full_name, email, city, signup_date) VALUES
    ('Иван Петров',    'ivan.petrov@example.com',    'Москва',           '2022-01-15'),
    ('Мария Смирнова',  'maria.smirnova@example.com', 'Санкт-Петербург', '2022-02-20'),
    ('Алексей Иванов',  'alexey.ivanov@example.com',  'Новосибирск',     '2022-03-05'),
    ('Ольга Кузнецова', 'olga.kuznetsova@example.com','Москва',          '2022-04-10'),
    ('Дмитрий Соколов', 'dmitry.sokolov@example.com', 'Казань',          '2022-05-01'),
    ('Екатерина Попова','ekaterina.popova@example.com','Москва',         '2022-06-18'),
    ('Сергей Лебедев',  'sergey.lebedev@example.com', 'Екатеринбург',    '2022-07-22'),
    ('Анна Козлова',    'anna.kozlova@example.com',   'Санкт-Петербург', '2022-08-30');

INSERT INTO categories (category_name, parent_id) VALUES
    ('Электроника', NULL),         -- 1
    ('Ноутбуки', 1),                -- 2
    ('Смартфоны', 1),                -- 3
    ('Дом и сад', NULL),             -- 4
    ('Кухня', 4),                    -- 5
    ('Книги', NULL);                 -- 6

INSERT INTO products (product_name, category_id, price) VALUES
    ('Ноутбук ProBook 15',   2, 75000.00),
    ('Ноутбук AirLight 13',  2, 95000.00),
    ('Смартфон Galaxy S',    3, 55000.00),
    ('Смартфон Pixel Lite',  3, 40000.00),
    ('Набор кастрюль Chef',  5, 8000.00),
    ('Чайник электрический', 5, 2500.00),
    ('Книга "SQL за 30 дней"', 6, 900.00),
    ('Книга "Python для всех"', 6, 1200.00);

INSERT INTO orders (customer_id, order_date, status) VALUES
    (1, '2023-01-10', 'completed'),
    (1, '2023-02-14', 'completed'),
    (2, '2023-01-20', 'completed'),
    (3, '2023-03-01', 'cancelled'),
    (4, '2023-03-15', 'completed'),
    (2, '2023-04-02', 'completed'),
    (5, '2023-04-10', 'pending'),
    (1, '2023-05-05', 'completed'),
    (6, '2023-05-20', 'completed'),
    (7, '2023-06-01', 'completed'),
    (3, '2023-06-15', 'completed'),
    (8, '2023-06-25', 'cancelled'),
    (2, '2023-07-01', 'completed'),
    (4, '2023-07-10', 'completed');

INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES
    (1, 1, 1, 75000.00),
    (1, 7, 2, 900.00),
    (2, 3, 1, 55000.00),
    (3, 5, 1, 8000.00),
    (3, 6, 2, 2500.00),
    (4, 4, 1, 40000.00),
    (5, 2, 1, 95000.00),
    (6, 8, 3, 1200.00),
    (7, 6, 1, 2500.00),
    (8, 1, 1, 75000.00),
    (8, 3, 1, 55000.00),
    (9, 7, 1, 900.00),
    (9, 8, 1, 1200.00),
    (10, 2, 1, 95000.00),
    (11, 5, 2, 8000.00),
    (12, 4, 1, 40000.00),
    (13, 3, 2, 55000.00),
    (14, 6, 1, 2500.00),
    (14, 7, 1, 900.00);

INSERT INTO employees (full_name, manager_id, position) VALUES
    ('Виктория Орлова', NULL, 'CEO'),
    ('Николай Волков',  1,    'Head of Data'),
    ('Татьяна Морозова',1,    'Head of Sales'),
    ('Павел Егоров',    2,    'Data Engineer'),
    ('Юлия Соловьёва',  2,    'Data Analyst'),
    ('Роман Никитин',   3,    'Sales Manager'),
    ('Ирина Волкова',   4,    'Junior Data Engineer');
