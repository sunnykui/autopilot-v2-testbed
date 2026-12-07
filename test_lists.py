import unittest

from lists import chunk


class ChunkTest(unittest.TestCase):
    def test_even_split(self) -> None:
        self.assertEqual(chunk([1, 2, 3, 4], 2), [[1, 2], [3, 4]])

    def test_last_chunk_shorter(self) -> None:
        self.assertEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_n_larger_than_list(self) -> None:
        self.assertEqual(chunk([1, 2], 5), [[1, 2]])

    def test_n_of_one(self) -> None:
        self.assertEqual(chunk([1, 2, 3], 1), [[1], [2], [3]])

    def test_empty_list(self) -> None:
        self.assertEqual(chunk([], 3), [])

    def test_does_not_modify_input(self) -> None:
        xs = [1, 2, 3]
        chunk(xs, 2)
        self.assertEqual(xs, [1, 2, 3])

    def test_n_less_than_one_raises(self) -> None:
        for n in (0, -1):
            with self.assertRaises(ValueError):
                chunk([1, 2], n)
        with self.assertRaises(ValueError):
            chunk([], 0)


if __name__ == "__main__":
    unittest.main()
