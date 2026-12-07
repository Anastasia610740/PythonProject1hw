"""Тесты для функций модуля src.processing.processing."""

from src.processing.processing import filter_by_state, sort_by_date


def test_filter_by_state_default() -> None:
    """По умолчанию остаются только операции со статусом EXECUTED."""
    operations = [
        {"id": 1, "state": "EXECUTED"},
        {"id": 2, "state": "CANCELED"},
        {"id": 3, "state": "EXECUTED"},
    ]
    result = filter_by_state(operations)
    assert result == [
        {"id": 1, "state": "EXECUTED"},
        {"id": 3, "state": "EXECUTED"},
    ]


def test_filter_by_state_custom() -> None:
    """Фильтрация по другому статусу."""
    operations = [
        {"id": 1, "state": "EXECUTED"},
        {"id": 2, "state": "CANCELED"},
    ]
    result = filter_by_state(operations, state="CANCELED")
    assert result == [{"id": 2, "state": "CANCELED"}]


def test_filter_by_state_empty() -> None:
    """На пустом списке возвращается пустой список."""
    assert filter_by_state([]) == []


def test_sort_by_date_desc() -> None:
    """По умолчанию сортировка от новых к старым."""
    operations = [
        {"id": 1, "date": "2019-07-03T18:35:29"},
        {"id": 2, "date": "2019-08-03T18:35:29"},
        {"id": 3, "date": "2019-01-03T18:35:29"},
    ]
    result = sort_by_date(operations)
    assert [op["id"] for op in result] == [2, 1, 3]


def test_sort_by_date_asc() -> None:
    """При reverse=False сортировка от старых к новым."""
    operations = [
        {"id": 1, "date": "2019-07-03T18:35:29"},
        {"id": 2, "date": "2019-08-03T18:35:29"},
    ]
    result = sort_by_date(operations, reverse=False)
    assert [op["id"] for op in result] == [1, 2]
