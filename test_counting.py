import unittest

from counting import word_count


class WordCountTest(unittest.TestCase):
    def test_example(self) -> None:
        self.assertEqual(word_count("Hi hi, there"), {"hi": 2, "there": 1})

    def test_empty_and_no_letters(self) -> None:
        self.assertEqual(word_count(""), {})
        self.assertEqual(word_count("123 !? _"), {})

    def test_digits_and_punctuation_split_words(self) -> None:
        self.assertEqual(word_count("don't a1b foo_bar"), {"don": 1, "t": 1, "a": 1, "b": 1, "foo": 1, "bar": 1})

    def test_unicode_letters(self) -> None:
        self.assertEqual(word_count("Café CAFÉ straße"), {"café": 2, "straße": 1})


if __name__ == "__main__":
    unittest.main()
