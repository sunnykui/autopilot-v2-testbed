"""Greatest common divisor."""


def gcd(a: int, b: int) -> int:
    """The greatest common divisor of non-negative integers a and b, by Euclid; ValueError if either is negative."""
    if a < 0 or b < 0:
        raise ValueError(f"gcd needs non-negative integers, got {a}, {b}")
    while b:
        a, b = b, a % b
    return a
