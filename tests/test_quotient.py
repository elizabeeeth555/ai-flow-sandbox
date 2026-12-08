import unittest

from quotient import divide


class DivideTest(unittest.TestCase):
    def test_positive(self):
        self.assertEqual(divide(7, 2), (3, 1))

    def test_negative_dividend(self):
        self.assertEqual(divide(-7, 2), (-3, -1))

    def test_negative_divisor(self):
        self.assertEqual(divide(7, -2), (-3, 1))

    def test_both_negative(self):
        self.assertEqual(divide(-7, -2), (3, -1))

    def test_large(self):
        self.assertEqual(divide(-(10**18 + 1), 1), (-(10**18 + 1), 0))

    def test_zero_divisor(self):
        with self.assertRaises(ValueError):
            divide(1, 0)


if __name__ == "__main__":
    unittest.main()
