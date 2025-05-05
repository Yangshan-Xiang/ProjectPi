from auxili.utils import *


# Currently only integer is accepted as attributes, only supports arithmetic with itself and int.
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

        d = greatest_common_divisor(numerator, denominator) # To reduce the fraction, only accept integer.
        self.numerator = numerator // d
        self.denominator = denominator // d

    def __float__(self):
        return self.numerator / self.denominator

    def __add__(self, other):
        if isinstance(other, int):
            return RationalNumber(self.numerator + self.denominator * other, self.denominator)
        elif isinstance(other, RationalNumber):
            return RationalNumber(self.numerator * other.denominator + self.denominator * other.numerator
                              , self.denominator * other.denominator)
        else:
            return NotImplemented


    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        if isinstance(other, int):
            return RationalNumber(self.numerator - self.denominator * other, self.denominator)
        elif isinstance(other, RationalNumber):
            return RationalNumber(self.numerator * other.denominator - self.denominator * other.numerator
                              , self.denominator * other.denominator)
        else:
            return NotImplemented

    def __rsub__(self, other):
        return self.__sub__(other) * -1

    def __mul__(self, other):
        if isinstance(other, int):
            return RationalNumber(self.numerator * other, self.denominator)
        elif isinstance(other, RationalNumber):
            return RationalNumber(self.numerator * other.numerator, self.denominator * other.denominator)
        else:
            return NotImplemented

    def __rmul__(self, other):
        return self.__mul__(other)

    def __rtruediv__(self, other):
        if isinstance(other, int):
            return RationalNumber(self.denominator * other, self.numerator)
        elif isinstance(other, RationalNumber):
            return RationalNumber(self.denominator * other.numerator, self.numerator * other.denominator)
        else:
            return NotImplemented

    def __truediv__(self, other):
        return 1 / self.__rtruediv__(other)

    def __repr__(self):
        return f"RationalNumber({self.numerator}, {self.denominator})"

    def __str__(self):
        if self.denominator == 1:
            return f"{self.numerator}"
        else:
            return f"{self.numerator}/{self.denominator}"