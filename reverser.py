"""Word-order reversal."""


def reverse_words(s: str) -> str:
    """Reverse the order of the space-separated words in s ("a b c" -> "c b a").

    Splits on single spaces, so runs of spaces and leading/trailing spaces are mirrored, not collapsed.
    """
    return " ".join(reversed(s.split(" ")))
