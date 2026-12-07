import unittest

from vowels import count_vowels


class CountVowelsTest(unittest.TestCase):
    def test_example(self) -> None:
        self.assertEqual(count_vowels("Hello"), 2)

    def test_both_cases(self) -> None:
        self.assertEqual(count_vowels("aeiouAEIOU"), 10)

    def test_no_vowels(self) -> None:
        self.assertEqual(count_vowels(""), 0)
        self.assertEqual(count_vowels("rhythm 123 !?"), 0)

    def test_only_plain_vowels_count(self) -> None:
        self.assertEqual(count_vowels("yY"), 0)
        self.assertEqual(count_vowels("éÜİ"), 0)


if __name__ == "__main__":
    unittest.main()
