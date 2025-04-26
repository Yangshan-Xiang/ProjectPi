# Currently only integer is accepted as attributes, and no arithmetic with other types of number
class RationalNumber:
    """
    A class to represent a rational number as a fractional number.

    Attributes:
        numerator (int): The numerator of the rational number.
        denominator (int): The denominator of the rational number.

    Methods:
        __add__(self, other): Add two rational numbers.
        __sub__(self, other): Subtract two rational numbers.
        __mul__(self, other): Multiply two rational numbers.
        __truediv__(self, other): Divide two rational numbers.


    """
    def __init__(self, numerator, denominator):
        from math import gcd  # Later might try to implement this as well
        d = gcd(numerator, denominator) # To reduce the fraction, only accept integer.
        self.numerator = numerator // d
        self.denominator = denominator // d

    def __add__(self, other):
        return RationalNumber(self.numerator * other.denominator + self.denominator * other.numerator
                              , self.denominator * other.denominator)

    def __sub__(self, other):
        return RationalNumber(self.numerator * other.denominator - self.denominator * other.numerator
                              , self.denominator * other.denominator)

    def __mul__(self, other):
        return RationalNumber(self.numerator * other.numerator, self.denominator * other.denominator)

    def __truediv__(self, other):
        return RationalNumber(self.numerator * other.denominator, self.denominator * other.numerator)

    def __repr__(self):
        return f"Rational({self.numerator}, {self.denominator})"

    def __str__(self):
        return f"{self.numerator}/{self.denominator}"