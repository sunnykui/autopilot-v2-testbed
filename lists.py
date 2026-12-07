"""Small list helpers."""


def chunk(xs: list, n: int) -> list[list]:
    """Split xs into consecutive lists of n items; the last may be shorter. Raises ValueError if n < 1."""
    if n < 1:
        raise ValueError(f"chunk size must be at least 1, got {n}")
    return [xs[i : i + n] for i in range(0, len(xs), n)]
