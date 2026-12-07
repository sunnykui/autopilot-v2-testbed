"""FizzBuzz."""


def fizzbuzz(n: int) -> list[str]:
    """The FizzBuzz strings for 1..n; [] when n < 1."""
    return [("Fizz" * (i % 3 == 0) + "Buzz" * (i % 5 == 0)) or str(i) for i in range(1, n + 1)]
