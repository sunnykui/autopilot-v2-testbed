"""A tiny module for exercising the autopilot end to end."""

import math
from fractions import Fraction


def add(a: int, b: int) -> int:
    return a + b


def mean(values: list[float]) -> float:
    if not values:
        return 0.0
    return sum(values) / len(values)


def median(values: list[float]) -> float:
    if not values:
        return 0.0
    if any(math.isnan(v) for v in values):
        # NaN is unordered, so sorting would make the result order-dependent.
        return math.nan
    ordered = sorted(values)
    mid = len(ordered) // 2
    if len(ordered) % 2:
        return float(ordered[mid])
    lo, hi = ordered[mid - 1], ordered[mid]
    if lo == hi:
        return float(lo)
    if math.isinf(lo) or math.isinf(hi):
        # An infinite endpoint dominates; hi - lo would be inf and give NaN.
        return float(lo + hi)
    # Exact rational arithmetic: no overflow and a single correct rounding.
    return float((Fraction(lo) + Fraction(hi)) / 2)
