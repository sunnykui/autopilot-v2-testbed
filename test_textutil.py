import unittest

from textutil import slugify


class SlugifyTest(unittest.TestCase):
    def test_example(self) -> None:
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_collapses_runs(self) -> None:
        self.assertEqual(slugify("a  --__ b"), "a-b")

    def test_strips_leading_and_trailing(self) -> None:
        self.assertEqual(slugify("  --Hi there--  "), "hi-there")

    def test_keeps_digits(self) -> None:
        self.assertEqual(slugify("Version 2.0"), "version-2-0")

    def test_already_slug(self) -> None:
        self.assertEqual(slugify("already-a-slug"), "already-a-slug")

    def test_empty_and_only_separators(self) -> None:
        self.assertEqual(slugify(""), "")
        self.assertEqual(slugify("!!! ???"), "")


if __name__ == "__main__":
    unittest.main()
