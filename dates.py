"""Calendar helpers."""


def is_leap(year: int) -> bool:
    """True if year is a leap year in the Gregorian calendar."""
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)
