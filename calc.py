"""A tiny module for exercising the autopilot end to end."""

import math
from fractions import Fraction


def add(a: int, b: int) -> int:
    """The sum of two integers."""
    return a + b


def mean(values: list[float]) -> float:
    if not values:
        return 0.0
    return sum(values) / len(values)


def median(values: list[float]) -> float:
    if not values:
        return 0.0
    if any(v != v for v in values):  # NaN check without float conversion
        # NaN is unordered, so sorting would make the result order-dependent.
        return math.nan
    ordered = sorted(values)
    mid = len(ordered) // 2
    if len(ordered) % 2:
        return float(ordered[mid])
    lo, hi = ordered[mid - 1], ordered[mid]
    if lo == hi:
        return float(lo)
    if abs(lo) == math.inf or abs(hi) == math.inf:
        # An infinite endpoint dominates. Avoid lo + hi: it would convert a
        # finite out-of-range integer to float and raise OverflowError.
        if lo == -math.inf and hi == math.inf:
            return math.nan
        return -math.inf if lo == -math.inf else math.inf
    # Exact rational arithmetic: no overflow and a single correct rounding.
    return float((Fraction(lo) + Fraction(hi)) / 2)


def maximum(values: list[float]) -> float:
    if not values:
        return 0.0
    return float(max(values))


def minimum(values: list[float]) -> float:
    if not values:
        raise ValueError("minimum of an empty list")
    return float(min(values))


def spread(values: list[float]) -> float:
    if not values:
        raise ValueError("spread of an empty list")
    return float(max(values) - min(values))


def clamp(value: float, low: float, high: float) -> float:
    if low > high:
        raise ValueError("clamp requires low <= high")
    if value < low:
        return low
    if value > high:
        return high
    return value


def sign(x: float) -> int:
    """-1 for negative numbers, 0 for zero, 1 for positive numbers."""
    if x != x:
        raise ValueError("sign of NaN is undefined")
    if x < 0:
        return -1
    if x > 0:
        return 1
    return 0
