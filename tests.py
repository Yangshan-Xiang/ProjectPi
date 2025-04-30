import unittest
import math
from approx.leibniz_pi import leibniz_pi
from approx.polygon_pi import polygon_pi, polygon_pi_iter
from num.RationalNumber import *

class TestFunctions(unittest.TestCase):
    def test_greatest_common_divisor(self):
        self.assertEqual(greatest_common_divisor(5, 2), 1)
        self.assertEqual(greatest_common_divisor(9, 12), 3)
        self.assertEqual(greatest_common_divisor(1071, 462), 21)
        self.assertEqual(greatest_common_divisor(0, 100), 100)
        self.assertEqual(greatest_common_divisor(50, 0), 50)

    def test_leibniz_pi(self):
        self.assertEqual(leibniz_pi(0), float(0))
        self.assertEqual(leibniz_pi(1), float(4))
        self.assertEqual(leibniz_pi(2), 8/3)

    def test_polygon_pi(self):
        self.assertEqual(polygon_pi(1), math.sqrt(2) * 22)

    def test_polygon_pi_iter(self):
        self.assertEqual(polygon_pi_iter(0), math.sqrt(2) * 2)


if __name__ == '__main__':
    unittest.main()