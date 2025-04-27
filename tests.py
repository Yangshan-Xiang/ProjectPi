import unittest
from num.RationalNumber import *

class TestFunctions(unittest.TestCase):
    def test_greatest_common_divisor(self):
        self.assertEqual(greatest_common_divisor(5, 2), 1)
        self.assertEqual(greatest_common_divisor(9, 12), 3)
        self.assertEqual(greatest_common_divisor(1071, 462), 21)
        self.assertEqual(greatest_common_divisor(0, 100), 100)
        self.assertEqual(greatest_common_divisor(50, 0), 50)

if __name__ == '__main__':
    unittest.main()