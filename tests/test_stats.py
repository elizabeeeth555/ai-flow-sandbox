import unittest

from stats import average


class AverageTest(unittest.TestCase):
    def test_exact(self):
        self.assertEqual(average([2, 4, 6]), 4)

    def test_round_down(self):
        self.assertEqual(average([1, 2, 4]), 2)

    def test_round_up(self):
        self.assertEqual(average([1, 2, 2]), 2)

    def test_half(self):
        self.assertEqual(average([2, 3]), 3)

    def test_negative_half(self):
        self.assertEqual(average([-2, -3]), -3)

    def test_large(self):
        self.assertEqual(average([10**17 + 1, 10**17 + 3]), 10**17 + 2)

    def test_type(self):
        self.assertIs(type(average([1, 2])), int)

    def test_empty(self):
        with self.assertRaises(ValueError):
            average([])


if __name__ == "__main__":
    unittest.main()
