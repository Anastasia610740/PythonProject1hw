from src.processing.processing import filter_by_state

# Тестовые данные — как в примерах из задания
operations = [
    {"id": 41428829, "state": "EXECUTED", "date": "2019-07-03T18:35:29"},
    {"id": 939719570, "state": "EXECUTED", "date": "2018-06-30T02:08:58"},
    {"id": 594226727, "state": "CANCELED", "date": "2018-09-12T21:27:25"},
    {"id": 615064591, "state": "CANCELED", "date": "2018-10-14T08:21:33"},
    {"id": 876543210, "state": "PENDING", "date": "2018-12-01T10:00:00"},
]

# Тест 1: фильтр по умолчанию (должны остаться только EXECUTED)
print("По умолчанию (EXECUTED):")
print(filter_by_state(operations))

# Тест 2: явное указание статуса CANCELED
print("\nЯвно указан CANCELED:")
print(filter_by_state(operations, state="CANCELED"))

# Тест 3: статус, которого нет в данных (пустой список — это нормально)
print("\nНесуществующий статус:")
print(filter_by_state(operations, state="CLOSED"))

from src.processing.processing import sort_by_date

print("\nСортировка (старые -> новые):")
print(sort_by_date(operations))

print("\nСортировка (новые -> старые):")
print(sort_by_date(operations, reverse=True))

print("\nСортировка по умолчанию (должно быть убывание):")
print(sort_by_date(operations))
