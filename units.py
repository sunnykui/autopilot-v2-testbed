"""Temperature conversion between Celsius and Fahrenheit."""


def c_to_f(c: float) -> float:
    """Degrees Celsius to degrees Fahrenheit."""
    return c * 9 / 5 + 32


def f_to_c(f: float) -> float:
    """Degrees Fahrenheit to degrees Celsius."""
    return (f - 32) * 5 / 9
