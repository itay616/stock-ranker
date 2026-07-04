from __future__ import annotations


def safe_divide(numerator: float, denominator: float) -> float | None:
    if denominator == 0:
        return None
    return numerator / denominator


def growth_rate(current: float, previous: float) -> float | None:
    if previous == 0:
        return None
    return (current - previous) / abs(previous)


def count_positive(values: list[float]) -> int:
    return sum(1 for value in values if value > 0)


def standard_deviation(values: list[float]) -> float:
    if not values:
        return 0.0
    average = sum(values) / len(values)
    variance = sum((value - average) ** 2 for value in values) / len(values)
    return variance**0.5


def is_rising(values: list[float], periods: int = 4) -> bool:
    if len(values) < periods:
        return False
    recent = values[-periods:]
    return all(recent[index] > recent[index - 1] for index in range(1, len(recent)))

