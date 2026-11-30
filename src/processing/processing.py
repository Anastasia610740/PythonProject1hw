from typing import Any


def filter_by_state(
    operations: list[dict[str, Any]],
    state: str = "EXECUTED",
) -> list[dict[str, Any]]:
    """Фильтрует список операций по статусу.

    По умолчанию оставляет только операции со статусом 'EXECUTED'.
    """
    return [operation for operation in operations if operation.get("state") == state]
