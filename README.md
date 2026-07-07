# Подготовка к собеседованию Data Engineer

Практический репозиторий для подготовки к собеседованию на позицию **Data Engineer**:
Python, SQL и PostgreSQL. Все задачи — с решениями и объяснениями, SQL можно
выполнить на реальной базе (в песочнице уже поднят PostgreSQL 16).

## Структура

```
.
├── theory/          Теория и вопросы-ответы (частые вопросы на собеседованиях)
│   ├── 00_study_plan.md
│   ├── 01_data_engineering_concepts.md
│   ├── 02_common_interview_questions.md
│   └── 03_system_design_questions.md
│
├── python/          Практика по Python для DE
│   ├── README.md
│   ├── exercises/   Задачи (что нужно реализовать самостоятельно)
│   ├── solutions/   Готовые решения с комментариями
│   └── tests/       Автотесты (pytest) — проверяют exercises и solutions
│
├── sql/             Практика по SQL
│   ├── schema.sql          Схема + тестовые данные (интернет-магазин)
│   ├── 01_basics.sql       SELECT/WHERE/JOIN — задания
│   ├── 02_aggregations.sql GROUP BY/HAVING — задания
│   ├── 03_window_functions.sql  Оконные функции — задания
│   ├── 04_ctes_recursive.sql    CTE, рекурсия — задания
│   ├── 05_advanced.sql          Подзапросы, self-join, аналитика — задания
│   └── solutions/               Решения ко всем файлам выше
│
├── postgresql/      Специфика PostgreSQL (то, что часто спрашивают отдельно)
│   ├── 01_indexes_and_explain.md
│   ├── 02_performance_tuning.md
│   ├── 03_partitioning.sql
│   ├── 04_transactions_locking.md
│   └── 05_architecture_internals.md
│
└── run_tests.sh     Скрипт, который прогоняет Python-тесты и применяет SQL к БД
```

## Как пользоваться

1. **Теория** — начни с `theory/00_study_plan.md`, там план подготовки по дням/темам.
2. **Python** — открывай файлы в `python/exercises/`, пиши решение прямо там,
   затем сверяйся с `python/solutions/`. Проверить себя можно тестами:

   ```bash
   cd python
   pip install -r requirements.txt
   pytest -q
   ```

3. **SQL** — база уже создана и заполнена. Прогони схему и пробуй писать запросы
   к заданиям, потом сравнивай с `sql/solutions/`:

   ```bash
   psql -U postgres -d interview_prep -f sql/schema.sql
   psql -U postgres -d interview_prep -f sql/01_basics.sql
   psql -U postgres -d interview_prep -f sql/solutions/01_basics_solutions.sql
   ```

4. **PostgreSQL** — читай `postgresql/*.md`, это конспект по индексам, `EXPLAIN`,
   партиционированию, транзакциям и внутреннему устройству — то, что чаще всего
   спрашивают именно "про постгрес", а не про SQL вообще.

5. Либо просто запусти всё разом:

   ```bash
   ./run_tests.sh
   ```

## Быстрый чеклист перед собеседованием

- [ ] Понимаю разницу OLTP/OLAP, ETL/ELT, DWH/Data Lake/Lakehouse
- [ ] Могу объяснить нормализацию (1NF–3NF) и когда денормализация оправдана
- [ ] Уверенно пишу JOIN (INNER/LEFT/RIGHT/FULL/CROSS), GROUP BY, HAVING
- [ ] Знаю оконные функции: `ROW_NUMBER`, `RANK`, `DENSE_RANK`, `LAG/LEAD`, `SUM() OVER (...)`
- [ ] Умею писать рекурсивные CTE (например, для иерархий)
- [ ] Понимаю, как читать `EXPLAIN (ANALYZE, BUFFERS)` и когда нужен индекс
- [ ] Знаю виды индексов в Postgres (B-tree, GIN, GiST, BRIN, Hash) и когда что применять
- [ ] Понимаю партиционирование (RANGE/LIST/HASH) и когда оно нужно
- [ ] Знаю уровни изоляции транзакций и MVCC в Postgres
- [ ] Могу спроектировать простой ETL/ELT pipeline "на салфетке" (system design)
- [ ] Уверенно пишу на Python: генераторы, работу с файлами/потоками, обработку ошибок,
      идемпотентность, батчинг, работу с `datetime`/timezone
