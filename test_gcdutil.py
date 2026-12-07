import unittest

from gcdutil import gcd


class TestGcd(unittest.TestCase):
    def test_known_values(self):
        cases = {
            (12, 18): 6, (18, 12): 6, (0, 5): 5, (5, 0): 5, (0, 0): 0,
            (7, 13): 1, (21, 7): 7, (9, 9): 9, (270, 192): 6,
        }
        for (a, b), expected in cases.items():
            with self.subTest(a=a, b=b):
                self.assertEqual(gcd(a, b), expected)

    def test_negative(self):
        for a, b in ((-1, 5), (5, -1), (-4, -6)):
            with self.subTest(a=a, b=b):
                with self.assertRaises(ValueError):
                    gcd(a, b)


if __name__ == "__main__":
    unittest.main()
