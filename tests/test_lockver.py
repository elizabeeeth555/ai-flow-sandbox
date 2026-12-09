import glob
import os
import unittest

import versions  # fails with ImportError until CALC-012 is implemented

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class LockVersionTest(unittest.TestCase):
    def test_constant(self):
        self.assertEqual(versions.LOCK_VERSION, "1.0.1")

    def test_lock_files(self):
        files = sorted(glob.glob(os.path.join(ROOT, "locks", "*.lock")))
        self.assertEqual(len(files), 5)
        for path in files:
            with open(path) as f:
                text = f.read()
            self.assertNotIn("==1.0.0", text, path)
            self.assertEqual(text.count("==1.0.1"), 70, path)


if __name__ == "__main__":
    unittest.main()
