import unittest

import greet  # fails with ImportError until CALC-015 is implemented
import helpers


class GreetTest(unittest.TestCase):
    def test_greet(self):
        self.assertEqual(greet.greet("  ada   lovelace "), "Hello, Ada Lovelace!")
        self.assertEqual(greet.greet("bob"), "Hello, Bob!")

    def test_normalize_name(self):
        self.assertEqual(helpers.normalize_name("  ada   lovelace "), "Ada Lovelace")
        self.assertEqual(helpers.normalize_name("BOB"), "Bob")

    def test_type(self):
        with self.assertRaises(TypeError):
            greet.greet(None)


if __name__ == "__main__":
    unittest.main()
