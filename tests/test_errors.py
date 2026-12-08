import unittest

from errors import CalcError


class CalcErrorTest(unittest.TestCase):
    def test_is_value_error(self):
        self.assertTrue(issubclass(CalcError, ValueError))


if __name__ == "__main__":
    unittest.main()
