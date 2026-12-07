"""Лабораторная №3. Условные конструкции."""

from math import isqrt


MONTHS = (
    "Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
    "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь",
)


def month(number):
    if 1 <= number <= 12:
        return MONTHS[number - 1]
    return "Введите номер от 1 до 12"


def stonks(n):
    if n > 40:
        return "stonks"
    if n < 40:
        return "not stonks"
    return "Ровно 40"


def is_year_leap(year):
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)


def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def maybe_swap(a, b):
    # В условии отрицательное основание в дробной степени не даёт
    # вещественной границы. Сохраняем знак основания для границы.
    lower = -(138 / 2)**1.3
    upper = abs((-69 / 28**5.1) * 4)
    return (b, a) if a > 3.6 * b or lower <= b <= upper else (a, b)


def statistics(numbers):
    if len(numbers) != 5:
        raise ValueError("Нужно ровно пять целых чисел.")
    return {
        "Все уникальны": len(set(numbers)) == 5,
        "Чётных": sum(n % 2 == 0 for n in numbers),
        "Отрицательных": sum(n < 0 for n in numbers),
        "В отрезке": sum(-256 <= n <= 1024 for n in numbers),
    }


def expression(a, b, c):
    numerator = (a**2 + b**3) * c + 3
    quotient, remainder = divmod(numerator, 4)
    if remainder:
        return numerator / 4, "результат дробный"
    return quotient, "чётное" if quotient % 2 == 0 else "нечётное"


def main():
    print(month(int(input("Номер месяца: "))))
    print("Чётное" if int(input("Целое число: ")) % 2 == 0 else "Нечётное")
    print(stonks(int(input("N: "))))
    print(is_year_leap(int(input("Год: "))))
    print(is_prime(int(input("Число для проверки простоты: "))))
    print(*maybe_swap(*map(float, input("Два числа: ").split())))
    for label, value in statistics(list(map(int, input("Пять целых: ").split()))).items():
        print(label, value)
    print(*expression(*map(int, input("Целые a b c: ").split())))


if __name__ == "__main__":
    main()
