# Индексы и `EXPLAIN` в PostgreSQL

## Виды индексов

| Индекс | Когда использовать |
|---|---|
| **B-tree** (по умолчанию) | Универсальный: `=`, `<`, `>`, `BETWEEN`, сортировка, `ORDER BY` |
| **Hash** | Только точное равенство `=`, редко нужен (B-tree почти всегда не хуже) |
| **GIN** | Полнотекстовый поиск, `jsonb`, массивы (`@>`, `?`, `tsvector`) |
| **GiST** | Геометрия, диапазоны, полнотекстовый поиск (менее оптимален, чем GIN, для jsonb) |
| **BRIN** | Очень большие таблицы с "физически упорядоченными" данными (например, лог по времени) — компактный, но грубый |
| **Составной (composite)** | Фильтрация/сортировка по нескольким колонкам сразу — важен порядок колонок! |
| **Частичный (partial)** | `CREATE INDEX ... WHERE status = 'active'` — индексируем только нужное подмножество |
| **Функциональный (expression)** | `CREATE INDEX ON t (lower(email))` — когда в запросе используется функция над колонкой |

### Правило порядка колонок в составном индексе

Индекс `(a, b, c)` эффективно поддерживает условия по `a`, по `(a, b)`, по
`(a, b, c)`, а также `ORDER BY a, b, c`. Он **не** ускоряет поиск только по
`b` или только по `c` без `a`. Правило: сначала колонки для равенства (`=`),
затем — для диапазона/сортировки.

```sql
-- Пример из sql/schema.sql: часто ищем заказы клиента за период
CREATE INDEX idx_orders_customer_date ON orders (customer_id, order_date);
```

## Как читать `EXPLAIN (ANALYZE, BUFFERS)`

```sql
EXPLAIN (ANALYZE, BUFFERS)
SELECT * FROM orders WHERE customer_id = 1;
```

На что смотреть:

1. **Тип узла**: `Seq Scan` (полное сканирование таблицы) vs `Index Scan` /
   `Index Only Scan` (используется индекс) vs `Bitmap Heap Scan` (комбинация
   нескольких индексов через битовую карту).
2. **`rows=X` (estimated) vs `actual rows=Y`** — большое расхождение сигнализирует
   об устаревшей статистике → нужен `ANALYZE table_name;`.
3. **`actual time=X..Y`** — Y — общее время на этот узел (включая дочерние).
   Ищи самый "дорогой" узел в плане — это точка оптимизации.
4. **`Buffers: shared hit=N read=M`** — `hit` — страницы нашлись в
   кэше (shared_buffers), `read` — пришлось читать с диска. Много `read` на
   горячем запросе — сигнал, что не хватает памяти под кэш или запрос читает
   слишком много данных.
5. **`Sort Method: external merge Disk`** — сортировка не влезла в
   `work_mem` и ушла на диск — обычно нужно поднять `work_mem` для сессии/запроса
   либо переписать запрос, либо добавить индекс, который избавит от сортировки.
6. **`Rows Removed by Filter`** — сколько строк было прочитано, но
   отфильтровано уже после сканирования — если число большое, индекс,
   вероятно, не покрывает условие фильтрации полностью.

### Пример: до и после индекса

```sql
-- До индекса — Seq Scan по всей таблице orders
EXPLAIN ANALYZE SELECT * FROM orders WHERE customer_id = 2;

CREATE INDEX idx_orders_customer_id ON orders (customer_id);

-- После индекса — Index Scan, гораздо меньше actual time на больших таблицах
EXPLAIN ANALYZE SELECT * FROM orders WHERE customer_id = 2;
```
На маленькой тестовой таблице планировщик может продолжать выбирать `Seq
Scan`, потому что при малом количестве строк это действительно дешевле —
это ожидаемое и правильное поведение, а не ошибка. Индексы "окупаются" на
больших объёмах данных.

## Когда индекс НЕ поможет / может помешать

- **Низкая селективность**: колонка `status` с 2-3 уникальными значениями на
  миллион строк — Postgres скорее всего проигнорирует индекс и сделает
  `Seq Scan`, и это правильно.
- **Функция над колонкой** без функционального индекса:
  `WHERE lower(email) = 'x'` не использует обычный индекс по `email`.
- **Неявное приведение типов**: `WHERE customer_id = '5'` (строка вместо
  числа) в некоторых случаях мешает планировщику использовать индекс.
- **Ведущий `%` в `LIKE`**: `WHERE name LIKE '%смит%'` — обычный B-tree не
  поможет, нужен `pg_trgm` + GIN/GiST индекс для триграммного поиска.
- **Высокая стоимость поддержки**: каждый индекс замедляет `INSERT`/`UPDATE`/
  `DELETE` и занимает место — не создавайте индексы "на всякий случай".

## `Index Scan` vs `Index Only Scan`

`Index Only Scan` возможен, если все нужные колонки запроса есть в самом
индексе (не нужно ходить в heap за дополнительными данными) — это быстрее.
Достигается с помощью **covering index** (`INCLUDE`):

```sql
CREATE INDEX idx_orders_customer_covering
    ON orders (customer_id)
    INCLUDE (order_date, status);
```

## Практика

```bash
psql -U postgres -d interview_prep -c "EXPLAIN ANALYZE SELECT * FROM orders WHERE customer_id = 1;"
psql -U postgres -d interview_prep -c "CREATE INDEX idx_orders_customer_id ON orders(customer_id);"
psql -U postgres -d interview_prep -c "ANALYZE orders;"
psql -U postgres -d interview_prep -c "EXPLAIN ANALYZE SELECT * FROM orders WHERE customer_id = 1;"
```
