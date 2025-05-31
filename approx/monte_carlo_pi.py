## Approximating Pi using Monte Carlo method:
# 1. Generate a large number of random points within a unit square
# 2. Count how many of these points fall within the unit circle 
# (distance from origin ≤ 1)
# 3. The ratio of points inside the circle to total points multiplied by 4 
# approximates π

import random

class MonteCarloPiApproximation:    
    def __init__(self, float_class, base=10, precision=16):
        """
        Initialize the Monte Carlo approximation with custom number class.
        
        Parameters:
        float_class : class
            The custom floating point class to use for calculations
        base : int
            The base for the floating point representation
        precision : int
            The precision for the floating point numbers
        """
        self.FloatClass = float_class
        self.b = base
        self.p = precision
        
        # Create constants we'll need using our custom float class
        self.zero = self.FloatClass(0, base, precision)
        self.one = self.FloatClass(1, base, precision)
        self.four = self.FloatClass(4, base, precision)
        
        # For storing results
        self.points_total = 0
        self.points_inside = 0
        self.approximations = []
        

    def _generate_random_point(self):
        """
        Generate a random point within the unit square [0,1] x [0,1],
        and convert it to our custom float class
        
        Returns: (FloatClass, FloatClass)
            A tuple representing the (x,y) coordinates of the random point
        """
        x_val = random.uniform(0, 1)
        y_val = random.random(0, 1)
        
        x = self.FloatClass(x_val, self.base, self.precision)
        y = self.FloatClass(y_val, self.base, self.precision)
        
        return x, y

    def _is_inside_circle(self, x, y):
        """
        Determine if a point (x,y) lies inside the unit circle.
        By checking if x^2 + y^2 <= 1
        
        Parameters:
        x, y : FloatClass
            Coordinates of the point
        
        Returns: bool
            True if the point is inside the unit circle, False otherwise
        """
        x_squared = x * x
        y_squared = y * y
        distance_squared = x_squared + y_squared
        return distance_squared <= self.one
        
    def estimate_pi(self, num_points=10000, verbose=False):
        """
        Estimate π by generating the specified number of random points.
        π ≈ 4 * (points inside circle / total points)
        
        Parameters:
        num_points : int
            The number of random points to generate
            
        Returns: FloatClass
            The approximation of π
        """
        #Reset (for fresh calculation and independent estimates for plotting)
        self.points_total = 0
        self.points_inside = 0  
        
        if num_points < 1:
            raise ValueError("num_points must be a positive integer")
        
        for _ in range(num_points): 
            x, y = self._generate_random_point()
            if x is None or y is None:
                raise RuntimeError("Failed to generate random point")
            self.points_total += 1
            
            if self._is_inside_circle(x, y):
                self.points_inside += 1
      
        if self.points_total == 0:
            raise RuntimeError("Cannot divide by 0 (no points generated)")
        
        pi_approximation = self.four * self.FloatClass(
            self.points_inside, self.base, self.precision) / self.FloatClass(
                self.points_total, self.base, self.precision)

        self.approximations.append(pi_approximation)

        if verbose:
            self.print_pi_approximations(pi_approximation)
        # Optional printing, only prints if verbose=True, 
        # to avoid repeated printing during multiple iterations

        return pi_approximation
        

    def print_pi_approximations(self):
        for pi_approximation in self.approximations:
            print(f"π = {approximation}")
            print(f"Error: {abs(pi_approximation - np.pi)}")
        
