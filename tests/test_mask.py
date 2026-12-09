import importlib.util
import unittest

if importlib.util.find_spec("mask") is None:
    raise unittest.SkipTest("CALC-009 is not merged yet")

import mask


class MaskTest(unittest.TestCase):
    def test_long(self):
        self.assertEqual(mask.mask_api_key("abcdefgh1234"), "********1234")
        self.assertEqual(mask.mask_api_key("abcd5678"), "****5678")

    def test_short(self):
        self.assertEqual(mask.mask_api_key("abc"), "***")
        self.assertEqual(mask.mask_api_key(""), "")

    def test_type(self):
        with self.assertRaises(TypeError):
            mask.mask_api_key(None)


if __name__ == "__main__":
    unittest.main()
