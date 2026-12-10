import unittest

import stats  # absent until implemented, so this test fails first


class Stats(unittest.TestCase):
    def test_average(self):
        self.assertEqual(stats.average([1, 2, 3]), 2)

    def test_average_pair(self):
        self.assertEqual(stats.average([2, 4]), 3)


if __name__ == "__main__":
    unittest.main()
