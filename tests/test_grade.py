import unittest

import grade  # fails with ImportError until CALC-014 is implemented


class GradeBoundaryPassTest(unittest.TestCase):
    def test_sixty_is_pass(self):
        self.assertEqual(grade.label(60), "pass")


class GradeBoundaryFailTest(unittest.TestCase):
    def test_sixty_is_fail(self):
        self.assertEqual(grade.label(60), "fail")


class GradeOthersTest(unittest.TestCase):
    def test_others(self):
        self.assertEqual(grade.label(100), "pass")
        self.assertEqual(grade.label(0), "fail")


if __name__ == "__main__":
    unittest.main()
