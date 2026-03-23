import re
from datetime import datetime

# Пример
# Встреча назначена на 2023-05-15 14:30:00 и 2024-12-31 23:59:59.
# не коректный пример Встреча назначена на 2023-05-15 14:30:00 и 2024-02-31 23:59:59.


def is_valid_date_time(match_str):
    """Проверяет корректность даты и времени"""
    try:
        # Парсим строку
        datetime.strptime(match_str, "%Y-%m-%d %H:%M:%S")
        return True
    except ValueError:
        return False


def find_datetime_in_text(text):
    # Регулярное выражение для базового формата
    # Годы 2000-2099, месяцы 01-12, дни 01-31, часы 00-23, минуты/секунды 00-59
    pattern = r'\b(20\d{2})-(0[1-9]|1[0-2])-(0[1-9]|[12]\d|3[01]) ([01]\d|2[0-3]):([0-5]\d):([0-5]\d)\b'

    # совпадения по шаблону
    matches = re.findall(pattern, text)

    # Проверка на коректность даты
    valid_dates = []
    for match in matches:
        date_time_str = f"{match[0]}-{match[1]}-{match[2]} {match[3]}:{match[4]}:{match[5]}"
        if is_valid_date_time(date_time_str):
            valid_dates.append(date_time_str)

    return valid_dates

text = input("Введите текст: ")

result = find_datetime_in_text(text)

print("\nНайденные даты и времени:")
if result:
    for i, dt in enumerate(result, 1):
        print(f"{i}. {dt}")
else:
    print("Даты и времени в формате ГГГГ-ММ-ДД ЧЧ:ММ:СС не найдено")