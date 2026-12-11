import unittest


class HumanBreakTest(unittest.TestCase):
    def test_break(self):
        self.fail("T20: 人間役がわざと入れた失敗（依頼書88c）")


if __name__ == "__main__":
    unittest.main()
