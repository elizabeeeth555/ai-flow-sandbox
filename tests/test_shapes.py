import math
import unittest

import shapes  # fails with ImportError until CALC-011 is implemented
from shapes import circle, rect, square, triangle


class ShapesTest(unittest.TestCase):
    def test_circle(self):
        self.assertAlmostEqual(circle.area(1), math.pi)
        self.assertAlmostEqual(circle.perimeter(2), 4 * math.pi)

    def test_square(self):
        self.assertEqual(square.area(3), 9)
        self.assertEqual(square.perimeter(3), 12)

    def test_rect(self):
        self.assertEqual(rect.area(2, 5), 10)
        self.assertEqual(rect.perimeter(2, 5), 14)

    def test_triangle(self):
        self.assertEqual(triangle.area(4, 3), 6)
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_negative(self):
        for call in (lambda: circle.area(-1), lambda: square.area(-1),
                     lambda: rect.area(-1, 2), lambda: triangle.area(-1, 2)):
            with self.assertRaises(ValueError):
                call()

    def test_package(self):
        self.assertEqual(shapes.NAMES, ("circle", "square", "rect", "triangle"))


if __name__ == "__main__":
    unittest.main()
