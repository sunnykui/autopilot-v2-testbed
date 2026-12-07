import unittest

from dates import is_leap


class TestIsLeap(unittest.TestCase):
    def test_divisible_by_400(self):
        self.assertTrue(is_leap(2000))
        self.assertTrue(is_leap(1600))

    def test_century_not_divisible_by_400(self):
        self.assertFalse(is_leap(1900))
        self.assertFalse(is_leap(2100))

    def test_divisible_by_4(self):
        self.assertTrue(is_leap(2024))
        self.assertTrue(is_leap(1996))

    def test_not_divisible_by_4(self):
        self.assertFalse(is_leap(2023))
        self.assertFalse(is_leap(2019))


if __name__ == "__main__":
    unittest.main()
