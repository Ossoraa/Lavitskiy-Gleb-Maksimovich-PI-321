"""Контрольный запуск упражнений без интерактивного ввода."""

import sys
from pathlib import Path

source_dir = Path(__file__).with_name("Python")
if source_dir.is_dir():
    sys.path.insert(0, str(source_dir))

from lab01 import split_seconds, triangle
from lab03 import is_prime, is_year_leap, month


def main():
    area, perimeter = triangle(3, 4, 5)
    if (area, perimeter) != (6, 12) or not is_prime(97) or not is_year_leap(2024):
        raise SystemExit("Ошибка контрольных вычислений")
    print(f"Треугольник 3–4–5: площадь {area:g}, периметр {perimeter:g}")
    print("86 461 с:", split_seconds(86_461))
    print("Месяц №12:", month(12))
    print("97 — простое число:", is_prime(97))
    print("2024 — високосный:", is_year_leap(2024))


if __name__ == "__main__":
    main()
