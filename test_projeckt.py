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

