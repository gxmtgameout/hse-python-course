"""
Задача 3 (base). Обработка логов.

Лог — список строк вида "LEVEL:message", например "INFO:start".

3.1. Верните список только сообщений (без "LEVEL:").
3.2. Верните список только уровней (INFO, WARN, ERROR).
3.3. Верните количество записей уровня "ERROR".
3.4. Верните список сообщений, длина которых больше 5.
3.5. Верните True, если есть хотя бы одна запись "ERROR:...".
"""


def messages(logs):
    # Вернуть список сообщений
    return [log.split(":", 1)[1] for log in logs]


def levels(logs):
    # Вернуть список уровней
    return [log.split(":", 1)[0] for log in logs]


def error_count(logs):
    # Посчитать записи уровня ERROR
    return sum(1 for log in logs if log.split(":", 1)[0] == "ERROR")


def long_messages(logs):
    # Вернуть сообщения длиной больше 5
    return [
        log.split(":", 1)[1]
        for log in logs
        if len(log.split(":", 1)[1]) > 5
    ]


def has_error(logs):
    # Проверить наличие хотя бы одной ошибки
    return any(log.startswith("ERROR:") for log in logs)


if __name__ == "__main__":
    logs = ["INFO:start", "WARN:slow", "ERROR:fail", "INFO:done", "ERROR:crash"]
    assert messages(logs) == ["start", "slow", "fail", "done", "crash"]
    assert levels(logs) == ["INFO", "WARN", "ERROR", "INFO", "ERROR"]
    assert error_count(logs) == 2
    assert long_messages(logs) == ["start", "crash"]
    assert has_error(logs) is True
    print("task3 (base): все тесты пройдены.")
