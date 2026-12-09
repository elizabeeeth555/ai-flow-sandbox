import unittest

import stubloop  # absent until implemented, so this test fails first


class StubLoop(unittest.TestCase):
    def test_answer(self):
        self.assertEqual(stubloop.answer(), 42)


if __name__ == "__main__":
    unittest.main()
