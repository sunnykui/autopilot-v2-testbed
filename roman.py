"""Integer to Roman numeral conversion."""

_NUMERALS = (
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
)


def to_roman(n: int) -> str:
    """The Roman numeral for n, which must be in 1..3999; ValueError otherwise."""
    if not 1 <= n <= 3999:
        raise ValueError(f"to_roman needs 1..3999, got {n}")
    parts = []
    for value, symbol in _NUMERALS:
        count, n = divmod(n, value)
        parts.append(symbol * count)
    return "".join(parts)
