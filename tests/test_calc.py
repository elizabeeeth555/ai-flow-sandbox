import unittest

import calc
from errors import CalcError


class CalcTest(unittest.TestCase):
    def test_add(self):
        self.assertEqual(calc.add(2, 3), 5)

    def test_multiply(self):
        self.assertEqual(calc.multiply(2, 3), 6)

    def test_divide(self):
        self.assertEqual(calc.divide(6, 3), 2)

    def test_divide_by_zero(self):
        with self.assertRaises(CalcError):
            calc.divide(1, 0)


if __name__ == "__main__":
    unittest.main()
