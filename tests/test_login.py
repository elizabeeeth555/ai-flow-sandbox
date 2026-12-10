import unittest

import login  # absent until implemented, so this test fails first


class Login(unittest.TestCase):
    def test_ok(self):
        self.assertTrue(login.valid_login("a", "12345678"))

    def test_short_password(self):
        self.assertFalse(login.valid_login("a", "1234567"))

    def test_empty_name(self):
        self.assertFalse(login.valid_login("", "12345678"))


if __name__ == "__main__":
    unittest.main()
