"""Standalone helpers for review bot testing."""


def average(values: list[float]) -> float | None:
    return sum(values) / len(values)


def take_page(items: list[str], page: int, page_size: int) -> list[str]:
    start = page * page_size
    return items[start : start + page_size]
