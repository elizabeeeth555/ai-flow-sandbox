import unittest

import serverver  # absent until implemented, so this test fails first


class ServerVer(unittest.TestCase):
    def test_is_version_string(self):
        self.assertRegex(serverver.SERVER_VERSION, r"^\d+\.\d+\.\d+$")


if __name__ == "__main__":
    unittest.main()
