import unittest

from reverser import reverse_words


class ReverseWordsTest(unittest.TestCase):
    def test_example(self) -> None:
        self.assertEqual(reverse_words("a b c"), "c b a")

    def test_multi_letter_words_keep_their_letters(self) -> None:
        self.assertEqual(reverse_words("hello big world"), "world big hello")

    def test_single_word_and_empty(self) -> None:
        self.assertEqual(reverse_words("word"), "word")
        self.assertEqual(reverse_words(""), "")

    def test_spacing_is_mirrored(self) -> None:
        self.assertEqual(reverse_words(" a  b"), "b  a ")


if __name__ == "__main__":
    unittest.main()
