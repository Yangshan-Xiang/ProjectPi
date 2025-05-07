from auxili.utils import *



class RationalNumber:
    """
    A class to represent a rational number as a fractional number.

    Args:
        numerator (int): The numerator of the rational number.
        denominator (int): The denominator of the rational number.
    """
    def __init__(self, numerator:int = 0, denominator:int = 1):
        if not isinstance(numerator, int) or not isinstance(denominator, int):
            raise TypeError("Numerator and denominator must be integers.")
        elif denominator == 0:
            raise ValueError("Denominator cannot be zero.")

        d = greatest_common_divisor(numerator, denominator) # To reduce the fraction, only accept integer
        # Put the sign in front of numerator
        if denominator < 0:
            self.numerator = -numerator // d
            self.denominator = -denominator // d
        else:
            self.numerator = numerator // d
            self.denominator = denominator // d

    def __float__(self):
        return self.numerator / self.denominator

    def __eq__(self, other):
        if isinstance(other, RationalNumber):
            return self.numerator * other.denominator == self.denominator * other.numerator
        elif isinstance(other, (int, float)):
            return float(self) == other
        else:
            return NotImplemented

    def __gt__(self, other):
        if isinstance(other, RationalNumber):
            return self.numerator * other.denominator > self.denominator * other.numerator
        elif isinstance(other, (int, float)):
            return float(self) > other
        else:
            return NotImplemented

    def __lt__(self, other):
        if isinstance(other, RationalNumber):
            return self.numerator * other.denominator < self.denominator * other.numerator
        elif isinstance(other, (int, float)):
            return float(self) < other
        else:
            return NotImplemented

    def __add__(self, other):
        if isinstance(other, RationalNumber):
            return RationalNumber(self.numerator * other.denominator + self.denominator * other.numerator
                              , self.denominator * other.denominator)
        elif isinstance(other, (int, float)):
            numerator, denominator = to_fraction(other)
            return RationalNumber(self.numerator * denominator + self.denominator * numerator
                              , self.denominator * denominator)
        else:
            return NotImplemented

    def __radd__(self, other):
        return self + other

    def __sub__(self, other):
        if isinstance(other, RationalNumber):
            return RationalNumber(self.numerator * other.denominator - self.denominator * other.numerator
                              , self.denominator * other.denominator)
        elif isinstance(other, (int, float)):
            numerator, denominator = to_fraction(other)
            return RationalNumber(self.numerator * denominator - self.denominator * numerator
                              , self.denominator * denominator)
        else:
            return NotImplemented

    def __rsub__(self, other):
        return (self - other) * -1

    def __mul__(self, other):
        if isinstance(other, RationalNumber):
            return RationalNumber(self.numerator * other.numerator, self.denominator * other.denominator)
        elif isinstance(other, (int, float)):
            numerator, denominator = to_fraction(other)
            return RationalNumber(self.numerator * numerator, self.denominator * denominator)
        else:
            return NotImplemented

    def __rmul__(self, other):
        return self * other

    def __truediv__(self, other):
        if isinstance(other, RationalNumber):
            return RationalNumber(self.numerator * other.denominator, self.denominator * other.numerator)
        elif isinstance(other, (int, float)):
            numerator, denominator = to_fraction(other)
            return RationalNumber(denominator * self.numerator, self.denominator * numerator)
        else:
            return NotImplemented

    def __rtruediv__(self, other):
        if isinstance(other, RationalNumber):
            return RationalNumber(self.denominator * other.numerator, self.numerator * other.denominator)
        elif isinstance(other, (int, float)):
            numerator, denominator = to_fraction(other)
            return RationalNumber(numerator * self.denominator, denominator * self.numerator)
        else:
            return NotImplemented

    def __neg__(self):
        return RationalNumber(-self.numerator, self.denominator)

    def __repr__(self):
        return f"RationalNumber({self.numerator}, {self.denominator})"

    def __str__(self):
        if self.denominator == 1:
            return f"{self.numerator}"
        else:
            return f"{self.numerator}/{self.denominator}"