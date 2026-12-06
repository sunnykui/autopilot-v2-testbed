"""Greeting shown on the shop's landing page."""


def greeting(name: str) -> str:
    return f"hi, {name or 'there'}"
