"""
Задача 5 (base). Таблица оценок.

Таблица — список списков: строки — студенты, столбцы — оценки.

5.1. Верните плоский список всех оценок (вложенный for).
5.2. Верните сумму всех оценок.
5.3. Верните максимальную оценку.
5.4. Верните количество оценок, равных 5.
5.5. Верните список средних оценок по каждому студенту.
"""


def flat(grades):
    # Вернуть плоский список всех оценок
    return [grade for student in grades for grade in student]


def total(grades):
    # Вернуть сумму всех оценок
    return sum(flat(grades))


def maximum(grades):
    # Вернуть максимальную оценку
    return max(flat(grades))


def count_fives(grades):
    # Посчитать количество пятёрок
    return sum(1 for grade in flat(grades) if grade == 5)


def averages(grades):
    # Вернуть средние оценки каждого студента
    return [sum(student) / len(student) for student in grades]


if __name__ == "__main__":
    grades = [[5, 4, 5], [3, 3, 4], [5, 5, 5]]
    assert flat(grades) == [5, 4, 5, 3, 3, 4, 5, 5, 5]
    assert total(grades) == 39
    assert maximum(grades) == 5
    assert count_fives(grades) == 5
    assert averages(grades) == [14 / 3, 10 / 3, 5.0]
    print("task5 (base): все тесты пройдены.")
