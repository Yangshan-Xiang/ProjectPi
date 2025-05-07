from auxili.utils import *

class FloatNumber:
    """
    A class to represent floating point numbers.

    Args:



    """
    def __init__(self, mantissa: int, exponent: int, precision:int=3, base:int=10):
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
        return float(self.m * self.b ** self.e)

    def __eq__(self, other):
        m, e = to_standard(float(other), self.p, self.b)
        return m == self.m and e == self.e

    def __gt__(self, other):
        return float(self) > float(other)

    def __lt__(self, other):
        return float(self) < float(other)

    def __add__(self, other):
        m, e = to_standard(float(self) + float(other), self.p, self.b)
        return FloatNumber(m, e, self.p , self.b)

    def __radd__(self, other):
        return self + other

    def __sub__(self, other):
        m, e = to_standard(float(self) - float(other), self.p, self.b)
        return FloatNumber(m, e, self.p , self.b)

    def __rsub__(self, other):
        return (self - other) * -1

    def __mul__(self, other):
        m, e = to_standard(float(self) * float(other), self.p, self.b)
        return FloatNumber(m, e, self.p, self.b)

    def __rmul__(self, other):
        return self * other

    def __truediv__(self, other):
        m, e = to_standard(float(self) / float(other), self.p, self.b)
        return FloatNumber(m, e, self.p, self.b)

    def __rtruediv__(self, other):
        m, e = to_standard(float(other) / float(self), self.p, self.b)
        return FloatNumber(m, e, self.p, self.b)

    def __neg__(self):
        return FloatNumber(-self.m, self.e, self.p, self.b)

    def __repr__(self):
        return f"FloatNumber({self.m}, {self.e}, {self.p}, {self.b})"

    def __str__(self):
        return f"{self.m} × {self.b} ^ {self.e}"
