"""Small text helpers."""

import re

_NON_ALNUM = re.compile(r"[^a-z0-9]+")


def slugify(s: str) -> str:
    """Lower-case s, collapse runs of non-alphanumeric characters to "-", and trim "-" from the ends."""
    return _NON_ALNUM.sub("-", s.lower()).strip("-")
