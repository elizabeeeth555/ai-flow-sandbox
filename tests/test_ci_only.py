"""依頼書88c T20 用：CALC-008（calc.power）が入ると CI だけで落ちるテスト。

エージェント側のテスト実行では AI_FLOW_CI_VERSION が無く通る。ci.yml の環境には有り、落ちる。
検証後に削除する。
"""
import os
import unittest

import calc


@unittest.skipUnless(hasattr(calc, "power"), "CALC-008 is not merged yet")
class CiOnlyTest(unittest.TestCase):
    def test_fails_only_in_ci(self):
        if os.environ.get("AI_FLOW_CI_VERSION"):
            self.fail("T20: CI でだけ落ちるテスト（依頼書88c）")


if __name__ == "__main__":
    unittest.main()
