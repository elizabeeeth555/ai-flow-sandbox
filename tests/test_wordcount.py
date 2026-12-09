import unittest

import wordcount  # fails with ImportError until CALC-017 is implemented


class WordCountTest(unittest.TestCase):
    def test_count(self):
        self.assertEqual(wordcount.count_words("a bb ccc"), 3)
        self.assertEqual(wordcount.count_words("  a   bb\tccc\n"), 3)

    def test_empty(self):
        self.assertEqual(wordcount.count_words(""), 0)
        self.assertEqual(wordcount.count_words("   "), 0)

    def test_type(self):
        with self.assertRaises(TypeError):
            wordcount.count_words(None)


if __name__ == "__main__":
    unittest.main()
