"""A tiny module for exercising the autopilot end to end."""

import math


def add(a: int, b: int) -> int:
    return a + b


def mean(values: list[float]) -> float:
    if not values:
        return 0.0
    return sum(values) / len(values)


def median(values: list[float]) -> float:
    if not values:
        return 0.0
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
    if lo >= 0 or hi <= 0:
        # Same sign: hi - lo cannot overflow, and neither can the result.
        return float(lo + (hi - lo) / 2)
    # Opposite signs: lo + hi cannot overflow.
    return float((lo + hi) / 2)
