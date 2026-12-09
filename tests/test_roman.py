import unittest

import roman  # fails with ImportError until CALC-013 is implemented


class RomanTest(unittest.TestCase):
    def test_values(self):
        for n, s in ((1, "I"), (4, "IV"), (9, "IX"), (14, "XIV"), (40, "XL"), (90, "XC"),
                     (400, "CD"), (1994, "MCMXCIV"), (3999, "MMMCMXCIX")):
            self.assertEqual(roman.to_roman(n), s)

    def test_range(self):
        for n in (0, -1, 4000):
            with self.assertRaises(ValueError):
                roman.to_roman(n)

    def test_type(self):
        for v in ("5", 2.0, None):
            with self.assertRaises(TypeError):
                roman.to_roman(v)


if __name__ == "__main__":
    unittest.main()
