"""Vowel counting."""


def count_vowels(s: str) -> int:
    """Count the vowels a, e, i, o, u in s, in either case."""
    return sum(c in "aeiouAEIOU" for c in s)
