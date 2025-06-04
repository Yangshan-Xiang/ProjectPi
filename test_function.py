import unittest
import math
from approx.leibniz_pi import leibniz_pi
from approx.polygon_pi import polygon_pi, polygon_pi_iter
from approx.monte_carlo_pi import *
from num.RationalNumber import *
from num.FloatNumber import *

class TestFunctions(unittest.TestCase):
    def test_RationalNumber(self):
        self.assertEqual(str(RationalNumber(1, -2)), '-1/2')
        self.assertEqual(-RationalNumber(1, 2), -0.5)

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

    def test_FloatNumber(self):
        self.assertEqual(str(FloatNumber(123, 2)), '123 × 10 ^ 2')
        self.assertEqual(-FloatNumber(1235, 2), -124000)
        self.assertEqual(FloatNumber(9, 0, 2, 3), FloatNumber(4, 1, 2, 3))
        self.assertEqual(FloatNumber(3, 2, 2) + FloatNumber(3, 2), 312)
        self.assertEqual(FloatNumber(3, -2, 2) + FloatNumber(3, -2, 10), 0.78)
        self.assertEqual(FloatNumber(123, 2) + FloatNumber(34, 2), 15700)
        self.assertEqual(FloatNumber(123, 2) + FloatNumber(340, 1), 15700)
        self.assertEqual(FloatNumber(340, 1) + FloatNumber(123, 2), 15700)
        self.assertEqual(FloatNumber(123, 2) + FloatNumber(34, 2), FloatNumber(1230, 1, precision=4) + FloatNumber(340, 1))

        self.assertEqual(FloatNumber(123, 2) + FloatNumber(123, 2), FloatNumber(246, 2))
        self.assertEqual(FloatNumber(123, 2) - FloatNumber(13, 2), 11000)
        self.assertEqual(FloatNumber(123, 2, 10, 9) - FloatNumber(13, 1, 10, 9), 12170)
        self.assertEqual(FloatNumber(123, 2) - FloatNumber(13, 1), 12200)
        self.assertEqual(FloatNumber(123, 1) - FloatNumber(13, 2), -70)
        self.assertEqual(FloatNumber(123, -2) * FloatNumber(3, 2), 369)
        self.assertEqual(FloatNumber(123, 2) / FloatNumber(3, 2), 41)

        self.assertEqual(FloatNumber(123, -3) + 1.3, 1.42)
        self.assertEqual(FloatNumber(123, -2) - 2.8, FloatNumber(-157, -2))
        self.assertEqual(FloatNumber(121, 2) * 9, FloatNumber(109, 3))
        self.assertEqual(FloatNumber(12, 2) * 2, FloatNumber(24, 2))


    def test_to_fraction(self):
        self.assertEqual(to_fraction(1.235), (1235, 1000))
        self.assertEqual(to_fraction(0), (0, 10))
        self.assertEqual(to_fraction(-1.2), (-12, 10))

    def test_to_standard(self):
        self.assertEqual(to_standard(0), (0, 0))
        self.assertEqual(to_standard(-1.235), (-124, -2))
        self.assertEqual(to_standard(1.235), (124, -2))
        self.assertEqual(to_standard(1.234), (123, -2))
        self.assertEqual(to_standard(1.235, 10, 2), (12, -1))
        self.assertEqual(to_standard(7, 2, 3), (7, 0))
        self.assertEqual(to_standard(9, 2, 3), (4, 1))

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

    def test_monte_carlo_pi(self):
        for n in [1000, 10000, 100000, 1000000]:
            result = monte_carlo_pi_approx(num_points=n)
            self.assertAlmostEqual(float(result), math.pi, delta=0.2)

import unittest
import math
from monte_carlo_pi import approx as monte_carlo_pi
from ramanujan import ramanujan_pi

class TestFunctions(unittest.TestCase):
    
    def test_monte_carlo_pi(self):
        for n in [1000, 10000, 100000, 1000000]:
            result = monte_carlo_pi(num_points=n)
            self.assertAlmostEqual(float(result), math.pi, delta=0.2)

    def test_ramanujan_accuracy(self):
        result = ramanujan_pi(5)
        self.assertAlmostEqual(result, math.pi, delta=1e-10)






