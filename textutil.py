"""Small text helpers."""

import re
import unicodedata

# Unicode-aware: \w covers all Unicode letters and digits (plus "_", excluded here).
_NON_ALNUM = re.compile(r"[\W_]+")


def slugify(s: str) -> str:
    """Lower-case s, collapse runs of non-alphanumeric characters to "-", and trim "-" from the ends."""
    return _NON_ALNUM.sub("-", unicodedata.normalize("NFC", s).lower()).strip("-")
