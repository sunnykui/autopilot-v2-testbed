import unittest

from fizz import fizzbuzz


class TestFizzBuzz(unittest.TestCase):
    def test_first_fifteen(self):
        self.assertEqual(
            fizzbuzz(15),
            ["1", "2", "Fizz", "4", "Buzz", "Fizz", "7", "8", "Fizz", "Buzz",
             "11", "Fizz", "13", "14", "FizzBuzz"],
        )

    def test_one(self):
        self.assertEqual(fizzbuzz(1), ["1"])

    def test_less_than_one(self):
        for n in (0, -1, -15):
            with self.subTest(n=n):
                self.assertEqual(fizzbuzz(n), [])


if __name__ == "__main__":
    unittest.main()
