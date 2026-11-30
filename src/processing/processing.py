from typing import Any


def filter_by_state(
    operations: list[dict[str, Any]],
    state: str = "EXECUTED",
) -> list[dict[str, Any]]:
    """Фильтрует список операций по статусу.

    По умолчанию оставляет только операции со статусом 'EXECUTED'.
    """
    return [operation for operation in operations if operation.get("state") == state]

def sort_by_date(
    operations: list[dict[str, Any]],
    reverse: bool = False,
) -> list[dict[str, Any]]:
    """Сортирует список операций по дате.

    По умолчанию — от старых к новым (reverse=False).
    При reverse=True — от новых к старым.
    """
    return sorted(operations, key=lambda operation: operation["date"], reverse=reverse)
