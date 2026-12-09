import importlib.util
import unittest

if importlib.util.find_spec("percent") is None:
    raise unittest.SkipTest("CALC-010 is not merged yet")

import percent


class PercentTest(unittest.TestCase):
    def test_range(self):
        self.assertEqual(percent.clamp_percent(50), 50)
        self.assertEqual(percent.clamp_percent(-1), 0)
        self.assertEqual(percent.clamp_percent(101.5), 100)


if __name__ == "__main__":
    unittest.main()
