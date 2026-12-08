import unittest

import expr


class ExprTest(unittest.TestCase):
    def check(self, text, expected):
        self.assertAlmostEqual(expr.evaluate(text), expected)

    def test_precedence(self):
        self.check("2+3*4", 14)
        self.check("(2+3)*4", 20)

    def test_left_associative(self):
        self.check("8-3-2", 3)
        self.check("8/4/2", 1)

    def test_power(self):
        self.check("2^3^2", 512)
        self.check("-2^2", -4)
        self.check("2^-1", 0.5)

    def test_unary_minus(self):
        self.check("--3", 3)

    def test_spaces(self):
        self.check("  2 + 3 *  ( 4 - 1 ) ", 11)

    def test_invalid(self):
        for text in ("1/0", "", "2+", "(1"):
            with self.subTest(text=text):
                with self.assertRaises(ValueError):
                    expr.evaluate(text)


if __name__ == "__main__":
    unittest.main()
