"""Word counting."""

import re
from collections import Counter

# A word is a run of letters (Unicode-aware: \w minus digits and "_").
_WORD = re.compile(r"[^\W\d_]+")


def word_count(text: str) -> dict[str, int]:
    """Map each lower-cased word (run of letters) in text to how many times it occurs."""
    return dict(Counter(w.lower() for w in _WORD.findall(text)))
