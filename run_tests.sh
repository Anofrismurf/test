#!/usr/bin/env bash
# =====================================================================
# Прогоняет всё, что можно автоматически проверить в этом репозитории:
#   1. Python-тесты (эталонные решения в python/solutions/)
#   2. Применение SQL-схемы и всех решений к тестовой БД PostgreSQL
#
# Требования: python3 + pip, psql с доступом к PostgreSQL
# (переменные окружения PGHOST/PGUSER/PGPASSWORD/PGDATABASE либо значения
# по умолчанию ниже).
# =====================================================================
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

PGHOST="${PGHOST:-localhost}"
PGUSER="${PGUSER:-postgres}"
PGPASSWORD="${PGPASSWORD:-postgres}"
PGDATABASE="${PGDATABASE:-interview_prep}"
export PGPASSWORD

echo "== Python: установка зависимостей и запуск pytest =="
python3 -m pip install -q -r "$REPO_ROOT/python/requirements.txt"
(cd "$REPO_ROOT/python" && python3 -m pytest -q)

echo
echo "== PostgreSQL: применение схемы и решений к базе $PGDATABASE =="
if command -v psql >/dev/null 2>&1; then
    psql -h "$PGHOST" -U "$PGUSER" -d "$PGDATABASE" -v ON_ERROR_STOP=1 -f "$REPO_ROOT/sql/schema.sql" >/dev/null
    for f in "$REPO_ROOT"/sql/solutions/*.sql; do
        echo "  -> $f"
        psql -h "$PGHOST" -U "$PGUSER" -d "$PGDATABASE" -v ON_ERROR_STOP=1 -f "$f" >/dev/null
    done
    psql -h "$PGHOST" -U "$PGUSER" -d "$PGDATABASE" -v ON_ERROR_STOP=1 -f "$REPO_ROOT/postgresql/03_partitioning.sql" >/dev/null
    echo "SQL OK"
else
    echo "psql не найден в PATH — пропускаю проверку SQL. Установи PostgreSQL client, чтобы прогнать эту часть."
fi

echo
echo "Готово."
