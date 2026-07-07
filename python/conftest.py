import sys
from pathlib import Path

# Гарантируем, что каталог python/ есть в sys.path, чтобы тесты могли делать
# `from _target import load` и импортировать пакеты exercises/ и solutions/
# независимо от того, откуда запущен pytest.
sys.path.insert(0, str(Path(__file__).parent))
