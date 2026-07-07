# План подготовки

Рассчитан на плотную подготовку. Порядок важнее сроков — двигайся по темам
последовательно, каждую закрепляй практикой из соответствующих папок.

## Блок 1. Основы и теория
- Прочитать `01_data_engineering_concepts.md`
- Прочитать `02_common_interview_questions.md`, закрыть глазами повторить ответы
- Разобрать `postgresql/05_architecture_internals.md`

## Блок 2. SQL
- Поднять схему `sql/schema.sql`
- Пройти по порядку: `01_basics.sql` → `02_aggregations.sql` →
  `03_window_functions.sql` → `04_ctes_recursive.sql` → `05_advanced.sql`
- Каждое задание — сначала решить самому, потом сравнить с `sql/solutions/`
- Обязательно прогнать `EXPLAIN ANALYZE` хотя бы на 3-4 запросах, понять план

## Блок 3. PostgreSQL специфика
- `postgresql/01_indexes_and_explain.md` — индексы и чтение планов
- `postgresql/02_performance_tuning.md` — тюнинг запросов и конфигурации
- `postgresql/03_partitioning.sql` — партиционирование, практика
- `postgresql/04_transactions_locking.md` — изоляция, блокировки, MVCC

## Блок 4. Python
- Пройти `python/exercises/` по порядку (структуры данных → алгоритмы →
  ETL-паттерны → генераторы/итераторы → ООП)
- Прогнать `pytest` в папке `python/`, добиться зелёных тестов своими решениями

## Блок 5. System Design / архитектура
- `theory/03_system_design_questions.md` — типовые задачи "спроектируй pipeline"
- Проговорить вслух 2-3 кейса: batch ETL, near-real-time CDC, обработка событий

## Блок 6. Финальный прогон
- Пройтись по чеклисту в корневом `README.md`
- Устроить себе mock-интервью: 3 SQL-задачи с рандомными вводными,
  1 Python-задача на генераторы/батчинг, 1 вопрос по архитектуре
