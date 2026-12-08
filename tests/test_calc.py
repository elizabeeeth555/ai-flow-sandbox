import unittest

import calc


class CalcTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(calc.add(2, 3), 5)

    def test_subtract_int(self):
        self.assertEqual(calc.subtract(5, 3), 2)
        self.assertEqual(calc.subtract(3, 5), -2)

    def test_subtract_float(self):
        self.assertAlmostEqual(calc.subtract(2.5, 1.0), 1.5)
        self.assertAlmostEqual(calc.subtract(0.3, 0.1), 0.2)

    def test_multiply(self):
        self.assertEqual(calc.multiply(2, 3), 6)

    def test_divide(self):
        self.assertEqual(calc.divide(6, 3), 2)


if __name__ == "__main__":
    unittest.main()
