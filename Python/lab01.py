"""Лабораторная №1. Арифметика, ввод и форматирование."""

from math import sqrt


def triangle(a, b, c):
    x, y, z = sorted((a, b, c))
    if x <= 0 or x + y <= z:
        raise ValueError("Из этих сторон нельзя построить треугольник.")
    perimeter = a + b + c
    half = perimeter / 2
    return sqrt(half * (half - a) * (half - b) * (half - c)), perimeter


def split_seconds(seconds):
    if seconds < 0:
        raise ValueError("Количество секунд должно быть неотрицательным.")
    days, remainder = divmod(seconds, 86400)
    hours, remainder = divmod(remainder, 3600)
    minutes, seconds = divmod(remainder, 60)
    return days, hours, minutes, seconds


def repeated_number(n):
    sign = -1 if n < 0 else 1
    digits = str(abs(n))
    return sign * sum(int(digits * count) for count in (1, 2, 3))


def main():
    print("Тренировочные вычисления")
    a, b, c = map(float, input("Введите a b c через пробел: ").split())
    print("x =", (a**2 + b**2 - c**3) / 2)

    b = float(input("1. b: "))
    print(5 * b)
    a, b = map(float, input("2–4. a b: ").split())
    print((a + b)**2)
    c = float(input("3. c: "))
    print(25 / c if c else "Деление на ноль")
    print(f"({a:g} + {b:g})² = {a:g}² + 2·({a:g})·({b:g}) + {b:g}² = {(a+b)**2:g}")

    try:
        area, perimeter = triangle(*map(float, input("5. Три стороны: ").split()))
        print(f"Площадь {area:g}, периметр {perimeter:g}")
    except ValueError as error:
        print(error)

    a, b = map(float, input("6. a b: ").split())
    print(((a**3 + 14) / 5) * b)
    x, n = map(int, input("7. Целые x n: ").split())
    print(x**2 // n if n else "Деление на ноль")
    x, y = map(float, input("8а. Два дробных числа: ").split())
    print(int(x // y) if y else "Деление на ноль")
    a, b = map(int, input("8б и 8в. Два натуральных числа: ").split())
    print("Произведение", a*b, "остаток", a % b if b else "Деление на ноль")
    days, hours, minutes, seconds = split_seconds(int(input("9. Всего секунд: ")))
    print(f"{days} дн. {hours} ч. {minutes} мин. {seconds} с.")
    print(repeated_number(int(input("10. Целое n: "))))


if __name__ == "__main__":
    main()
