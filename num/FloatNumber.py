from auxili.utils import *

class FloatNumber:
    """
    A class to represent floating point numbers.

    Args:



    """
    def __init__(self, mantissa: int, exponent: int, base: int=10, precision: int=3):
        self.b = base
        self.m = mantissa
        self.e = exponent
        self.p = precision # Valid number of digits for mantissa in given base.
        m_min = - base ** precision + 1
        m_max = base ** precision -1

        if not isinstance(mantissa, int) or not isinstance(exponent, int) or not isinstance(base, int) or not isinstance(precision, int):
            raise TypeError("Mantissa, exponent, base and precision must be integers.")
        elif mantissa < m_min or mantissa > m_max:
            raise ValueError(f"Invalid mantissa {mantissa} given base {base} and precision {precision}.")

    def __float__(self):
        return self.m * self.b ** self.e

    def __add__(self, other):
        m, e = mantissa_exponent(self.__float__() + other.__float__(), self.b, self.p)
        return FloatNumber(m, e, self.b , self.p)

    def __radd__(self, other):
        return self.__add__(other)
