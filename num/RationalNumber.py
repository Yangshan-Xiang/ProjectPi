def greatest_common_divisor(a:int, b:int) -> int:
    """
    A function to find the greatest common divisor of a and b using the Euclidean algorithm.

    Parameters:
        a (int): The first number.
        b (int): The second number.

    Returns:
        int: The greatest common divisor of a and b.
    """
    if not isinstance(a, int) or not isinstance(b, int):
        raise TypeError("Input values must be integers.")
    while b != 0:
        a, b = b, a % b
    else:
        return a


# Currently only integer is accepted as attributes, only supports arithmetic with itself and int.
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
    def __init__(self, numerator=0, denominator=1):
        if not isinstance(numerator, int) or not isinstance(denominator, int):
            raise TypeError("Numerator and denominator must be integers.")
        elif denominator == 0:
            raise ValueError("Denominator cannot be zero.")

        d = greatest_common_divisor(numerator, denominator) # To reduce the fraction, only accept integer.
        self.numerator = numerator // d
        self.denominator = denominator // d

    def __float__(self):
        return float(self.numerator / self.denominator)

    def __add__(self, other):
        if isinstance(other, int):
            return RationalNumber(self.numerator + self.denominator * other, self.denominator)
        else:
            return RationalNumber(self.numerator * other.denominator + self.denominator * other.numerator
                              , self.denominator * other.denominator)

    def __radd__(self, other):
        return self.__add__(other)

    def __sub__(self, other):
        if isinstance(other, int):
            return RationalNumber(self.numerator - self.denominator * other, self.denominator)
        else:
            return RationalNumber(self.numerator * other.denominator - self.denominator * other.numerator
                              , self.denominator * other.denominator)

    def __rsub__(self, other):
        return self.__sub__(other) * -1

    def __mul__(self, other):
        if isinstance(other, int):
            return RationalNumber(self.numerator * other, self.denominator)
        else:
            return RationalNumber(self.numerator * other.numerator, self.denominator * other.denominator)

    def __rmul__(self, other):
        return self.__mul__(other)

    def __rtruediv__(self, other):
        if isinstance(other, int):
            return RationalNumber(self.denominator * other, self.numerator)
        else:
            return RationalNumber(self.denominator * other.numerator, self.numerator * other.denominator)

    def __truediv__(self, other):
        return 1 / self.__rtruediv__(other)

    def __repr__(self):
        return f"Rational({self.numerator}, {self.denominator})"

    def __str__(self):
        if self.denominator == 1:
            return f"{self.numerator}"
        else:
            return f"{self.numerator}/{self.denominator}"