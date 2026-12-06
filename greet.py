"""Greeting shown on the shop's landing page."""


def greeting(name: str) -> str:
    return f"hello, {name or 'there'}"
