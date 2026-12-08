import unittest

from limit import limit


class LimitTest(unittest.TestCase):
    def test_inside(self):
        self.assertEqual(limit(3, 0, 5), 3)

    def test_below(self):
        self.assertEqual(limit(-1, 0, 5), 0)

    def test_above(self):
        self.assertEqual(limit(10, 0, 5), 5)


class LimitValueTest(unittest.TestCase):
    def test_large_value(self):
        self.assertEqual(limit(10, 0, 5), 10)


if __name__ == "__main__":
    unittest.main()
