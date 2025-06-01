## Approximating Pi using Monte Carlo method:
# 1 - Generate a large number of random points within unit square [0,1]x[0,1]
# 2 - Count how many of these points fall within the (quarter) unit circle 
# 3 - The ratio of points inside the quarter unit circle (i.e. π / 4) to 
# total points (i.e. area of the unit square = 1)
# multiplied by 4 gives the approximate value of π (area of unit circle)

import random
import numpy as np
from num.FloatNumber import FloatNumber
from auxili.utils import to_standard

def monte_carlo_pi_approx(num_points=10000, base=10, precision=16, verbose=False):
    """
    Approximate π using Monte Carlo method with custom FloatNumber class

    Args:
        num_points (int): The number of points to generate
        base (int): The base of the number system
        precision (int): The precision of the number system
        verbose (bool): Whether to print the results

    Returns:
        The approximate value of π
    """
    # Set up values using custom FloatNumber class
    points_inside = FloatNumber(0, 0, base, precision)
    #this resets at each iteration, providing fresh independent estimates 
    one = FloatNumber(1, 0, base, precision)
    four = FloatNumber(4, 0, base, precision)
    total_points = FloatNumber(num_points, 0, base, precision)
    
    for i in range(num_points):
        # Generate random points within the unit square [0,1]x[0,1] 
        x_rand = random.random() # generates random points in [0,1)
        y_rand = random.random()
        
        # Convert to custom float number
        x_mantissa, x_exponent = to_standard(x_rand, base, precision)
        y_mantissa, y_exponent = to_standard(y_rand, base, precision)
        
        x = FloatNumber(x_mantissa, x_exponent, base, precision)
        y = FloatNumber(y_mantissa, y_exponent, base, precision)

        if x is None or y is None:
            raise RuntimeError("Failed to generate random point")

        # Check if point is inside quarter unit circle
        if x * x + y * y <= one:
            points_inside = points_inside + 1
    
    if total_points is None:
        raise RuntimeError("Cannot divide by 0 (no points generated)")
        
    # Calculate π approximation: 4 * (points inside / total points)
    pi_approximation = four * (points_inside / total_points)

    if verbose:
        print_pi_approximations(pi_approximation)
        # Optional printing, only prints if verbose=True, 
        # to avoid repeated printing during multiple iterations
    
    return pi_approximation


def print_pi_approximations(pi_approximation):
    """
    Function to be optionally called within the monte_carlo_pi_approx function
    to print the results of the approximation
    """
    print(f"π = {approximation}.__str__()")
    print(f"Error: {abs(pi_approximation - np.pi)}")
