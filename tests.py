import unittest
import math
from approx.leibniz_pi import leibniz_pi
from approx.polygon_pi import polygon_pi, polygon_pi_iter
from num.RationalNumber import *
from num.FloatNumber import *

class TestFunctions(unittest.TestCase):
    def test_RationalNumber(self):
        self.assertEqual(str(RationalNumber(1, -2)), '-1/2')

        self.assertEqual(RationalNumber(1, 2) + RationalNumber(1, 2), 1)
        self.assertEqual(RationalNumber(1, 2) - RationalNumber(1, 2), 0)
        self.assertEqual(RationalNumber(1, 2) * RationalNumber(1, 2), 0.25)
        self.assertEqual(RationalNumber(1, 2) / RationalNumber(1, 2), 1)

        self.assertEqual(RationalNumber(1, 2) + 2.5, 3)
        self.assertEqual(RationalNumber(1, 2) - 2.8, -2.3)
        self.assertEqual(RationalNumber(1, 2) * 2, 1)
        self.assertEqual(RationalNumber(1, 2) / 2, 0.25)

        self.assertEqual(2 + RationalNumber(1, 2), RationalNumber(5, 2))
        self.assertEqual(1 - RationalNumber(3, 2), RationalNumber(-1, 2))
        self.assertEqual(-1 * RationalNumber(1, 2), RationalNumber(-1, 2))
        self.assertEqual(2 / RationalNumber(3, 2), RationalNumber(4, 3))

        self.assertFalse(RationalNumber(1, 2) > RationalNumber(3))
        self.assertTrue(RationalNumber(1, 2) < 3)


    def test_to_fraction(self):
        self.assertEqual(to_fraction(1.235), (1235, 1000))
        self.assertEqual(to_fraction(0), (0, 10))
        self.assertEqual(to_fraction(-1.2), (-12, 10))

    def test_to_standard(self):
        self.assertEqual(to_standard(0), (0, 0))
        self.assertEqual(to_standard(-1.235), (-124, -2))
        self.assertEqual(to_standard(1.235), (124, -2))
        self.assertEqual(to_standard(1.234), (123, -2))
        self.assertEqual(to_standard(1.235, 2), (12, -1))

    def test_greatest_common_divisor(self):
        self.assertEqual(greatest_common_divisor(5, 2), 1)
        self.assertEqual(greatest_common_divisor(5, -2), 1)
        self.assertEqual(greatest_common_divisor(9, -3), 3)
        self.assertEqual(greatest_common_divisor(-9, 3), 3)
        self.assertEqual(greatest_common_divisor(0, 100), 100)
        self.assertEqual(greatest_common_divisor(50, 0), 50)

    def test_leibniz_pi(self):
        self.assertEqual(leibniz_pi(0), float(0))
        self.assertEqual(leibniz_pi(1), float(4))
        self.assertEqual(leibniz_pi(2), 8/3)

    def test_polygon_pi(self):
        self.assertEqual(polygon_pi(1), math.sqrt(2) * 2)

    def test_polygon_pi_iter(self):
        self.assertEqual(polygon_pi_iter(0), math.sqrt(2) * 2)


if __name__ == '__main__':
    unittest.main()