"""Word counting."""

from collections import Counter


def word_count(text: str) -> dict[str, int]:
    """Map each lower-cased word (run of letters) in text to how many times it occurs."""
    # str.isalpha() is true only for Unicode letters, so digits, superscripts,
    # fractions and other numerics separate words just like punctuation does.
    letters_only = "".join(c if c.isalpha() else " " for c in text)
    return dict(Counter(w.lower() for w in letters_only.split()))
