import json
import os
import unittest

import retry  # fails with ImportError until CALC-016 is implemented

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class RetryTest(unittest.TestCase):
    def test_default_attempts(self):
        self.assertEqual(retry.DEFAULT_ATTEMPTS, 5)

    def test_run(self):
        calls = []

        def flaky():
            calls.append(1)
            if len(calls) < 4:
                raise RuntimeError("again")
            return "ok"

        self.assertEqual(retry.run(flaky), "ok")
        self.assertEqual(len(calls), 4)

    def test_gives_up(self):
        calls = []

        def broken():
            calls.append(1)
            raise RuntimeError("no")

        with self.assertRaises(RuntimeError):
            retry.run(broken)
        self.assertEqual(len(calls), 5)

    def test_flow_setting_matches(self):
        with open(os.path.join(ROOT, ".ai-flow", "config", "flow.yml")) as f:
            self.assertEqual(json.load(f)["max_rounds"], retry.DEFAULT_ATTEMPTS)


if __name__ == "__main__":
    unittest.main()
