import math
import unittest

from calc import add, clamp, maximum, mean, median, minimum, sign, spread


class CalcTest(unittest.TestCase):
    def test_add(self) -> None:
        self.assertEqual(add(2, 3), 5)

    def test_mean(self) -> None:
        self.assertEqual(mean([1.0, 2.0, 3.0]), 2.0)

    def test_mean_empty(self) -> None:
        self.assertEqual(mean([]), 0.0)

    def test_median_odd(self) -> None:
        self.assertEqual(median([3.0, 1.0, 2.0]), 2.0)

    def test_median_even(self) -> None:
        self.assertEqual(median([4.0, 1.0, 3.0, 2.0]), 2.5)

    def test_median_even_large_values_do_not_overflow(self) -> None:
        self.assertEqual(median([1e308, 1e308]), 1e308)
        self.assertEqual(median([-1e308, -1e308]), -1e308)
        self.assertEqual(median([1e308, 1.6e308]), 1.3e308)
        self.assertEqual(median([-1e308, -1.6e308]), -1.3e308)
        self.assertEqual(median([-1.7e308, 1.7e308]), 0.0)

    def test_median_even_with_infinity(self) -> None:
        inf = float("inf")
        self.assertEqual(median([-inf, -1.0]), -inf)
        self.assertEqual(median([-inf, 0.0]), -inf)
        self.assertEqual(median([-inf, 5.0]), -inf)
        self.assertEqual(median([1.0, inf]), inf)
        self.assertEqual(median([0.0, inf]), inf)
        self.assertEqual(median([-1.0, inf]), inf)
        self.assertEqual(median([10**400, inf]), inf)
        self.assertEqual(median([-inf, -(10**400)]), -inf)
        self.assertEqual(median([-inf, 10**400]), -inf)
        self.assertEqual(median([-(10**400), inf]), inf)
        self.assertTrue(math.isnan(median([-inf, inf])))

    def test_median_even_is_correctly_rounded(self) -> None:
        self.assertEqual(
            median([0.9999999999999999, 2.0000000000000004]), 1.5000000000000002
        )
        self.assertEqual(median([5e-324, 1e-323]), 1e-323)
        self.assertEqual(median([-5e-324, -1e-323]), -1e-323)

    def test_median_nan_is_order_independent(self) -> None:
        n = float("nan")
        for values in ([n, 1.0, 2.0], [1.0, n, 2.0], [1.0, 2.0, n], [n, 1.0]):
            self.assertTrue(math.isnan(median(values)), values)

    def test_median_huge_integers(self) -> None:
        self.assertEqual(median([-(10**400), 10**400]), 0.0)
        self.assertEqual(median([10**400, 1, -(10**400)]), 1.0)
        self.assertEqual(median([1, 2]), 1.5)

    def test_median_empty(self) -> None:
        self.assertEqual(median([]), 0.0)

    def test_maximum(self) -> None:
        self.assertEqual(maximum([1.0, 5.0, 3.0]), 5.0)

    def test_maximum_negative(self) -> None:
        self.assertEqual(maximum([-4.0, -2.0, -9.0]), -2.0)

    def test_maximum_returns_float(self) -> None:
        result = maximum([1, 5, 3])
        self.assertEqual(result, 5.0)
        self.assertIsInstance(result, float)

    def test_maximum_empty(self) -> None:
        self.assertEqual(maximum([]), 0.0)

    def test_minimum(self) -> None:
        self.assertEqual(minimum([3.0, 1.0, 5.0]), 1.0)

    def test_minimum_negative(self) -> None:
        self.assertEqual(minimum([-4.0, -2.0, -9.0]), -9.0)

    def test_minimum_returns_float(self) -> None:
        result = minimum([3, 1, 5])
        self.assertEqual(result, 1.0)
        self.assertIsInstance(result, float)

    def test_minimum_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            minimum([])

    def test_spread(self) -> None:
        self.assertEqual(spread([1.0, 2.0, 5.0]), 4.0)

    def test_spread_unordered_negative(self) -> None:
        self.assertEqual(spread([3.0, -2.0, 5.0]), 7.0)

    def test_spread_single(self) -> None:
        self.assertEqual(spread([4.0]), 0.0)

    def test_spread_returns_float(self) -> None:
        result = spread([1, 2, 5])
        self.assertEqual(result, 4.0)
        self.assertIsInstance(result, float)

    def test_spread_empty_raises(self) -> None:
        with self.assertRaises(ValueError):
            spread([])

    def test_clamp_below_inside_above(self) -> None:
        self.assertEqual(clamp(-5, 0, 10), 0)
        self.assertEqual(clamp(5, 0, 10), 5)
        self.assertEqual(clamp(15, 0, 10), 10)

    def test_clamp_equal_bounds(self) -> None:
        self.assertEqual(clamp(1, 3, 3), 3)
        self.assertEqual(clamp(3, 3, 3), 3)
        self.assertEqual(clamp(7, 3, 3), 3)

    def test_clamp_inverted_bounds_raises(self) -> None:
        with self.assertRaises(ValueError):
            clamp(5, 10, 0)

    def test_sign_negative(self) -> None:
        self.assertEqual(sign(-5), -1)
        self.assertEqual(sign(-0.5), -1)
        self.assertEqual(sign(-(10**400)), -1)

    def test_sign_zero(self) -> None:
        self.assertEqual(sign(0), 0)
        self.assertEqual(sign(0.0), 0)
        self.assertEqual(sign(-0.0), 0)

    def test_sign_positive(self) -> None:
        self.assertEqual(sign(5), 1)
        self.assertEqual(sign(0.5), 1)
        self.assertEqual(sign(10**400), 1)

    def test_sign_nan_raises(self) -> None:
        with self.assertRaises(ValueError):
            sign(float("nan"))


if __name__ == "__main__":
    unittest.main()
