"""Модуль processing: фильтрация и сортировка операций."""

from typing import Any


def filter_by_state(
    operations: list[dict[str, Any]],
    state: str = "EXECUTED",
) -> list[dict[str, Any]]:
    """Фильтрует список операций по статусу.

    :param operations: Список словарей с данными об операциях.
    :param state: Статус для фильтрации (по умолчанию — 'EXECUTED').
    :return: Отфильтрованный список операций.
    """
    return [operation for operation in operations if operation.get("state") == state]


def sort_by_date(
    operations: list[dict[str, Any]],
    reverse: bool = True,
) -> list[dict[str, Any]]:
    """Сортирует список операций по дате.

    По умолчанию — от новых к старым (reverse=True).
    При reverse=False — от старых к новым.
    """
    return sorted(operations, key=lambda operation: operation["date"], reverse=reverse)
