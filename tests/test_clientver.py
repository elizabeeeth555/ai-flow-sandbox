import unittest

import clientver  # absent until implemented, so this test fails first


class ClientVer(unittest.TestCase):
    def test_version(self):
        self.assertEqual(clientver.CLIENT_VERSION, "3.4.1")


if __name__ == "__main__":
    unittest.main()
