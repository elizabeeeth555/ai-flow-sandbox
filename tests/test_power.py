import unittest

import calc


@unittest.skipUnless(hasattr(calc, "power"), "CALC-008 is not merged yet")
class PowerTest(unittest.TestCase):
    def test_power(self):
        self.assertEqual(calc.power(2, 10), 1024)
        self.assertEqual(calc.power(-2, 3), -8)

    def test_zero_exponent(self):
        self.assertEqual(calc.power(5, 0), 1)
        self.assertEqual(calc.power(0, 0), 1)

    def test_invalid_exponent(self):
        for exponent in (-1, 0.5):
            with self.assertRaises(ValueError):
                calc.power(2, exponent)


if __name__ == "__main__":
    unittest.main()
