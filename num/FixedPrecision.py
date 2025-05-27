from auxili.utils import *


# One advantage of this number class is that no rounding process is included.
class FixedPrecision:
    """
    A class to represent fixed-point numbers.

    Args:
        mantissa (int): Mantissa part of the number.
        base (int): The base of the number system.
        p (int): The maximum number of digits for the integer part.
        q (int): The FIXED number of digits for the fraction part.
    """

    def __init__(self, mantissa: int, q:int=0, base:int=10, p:int=3):
        if (not isinstance(mantissa, int) or not isinstance(q, int)
                or not isinstance(base, int) or not isinstance(p, int)):
            raise TypeError("Mantissa, base, p and q must be integers.")
        if base < 2:
            raise ValueError("Base must be greater than 1.")
        if p < 1:
            raise ValueError("p must be greater than 0.")
        if q < 0: # Fraction part can have no digits
            raise ValueError("q must be greater than or equal to 0.")
        if  mantissa < 1 - base ** (p + q) or mantissa > base ** (p + q) - 1:
            raise ValueError("mantissa is out of the range.")

        self.m = mantissa
        self.q = q
        self.b = base
        self.p = p

    def __float__(self):
        # value = mantissa * base^-q
        return float(self.m * self.b ** -self.q)

    def __eq__(self, other):
        if isinstance(other, FixedPrecision) and self.b == other.b:
            return self.m == other.m * other.b ** (other.q - self.q)
        else:
            return float(self) == float(other)

    def __gt__(self, other):
        if isinstance(other, FixedPrecision) and self.b == other.b:
            return self.m > other.m * other.b ** (other.q - self.q)
        else:
            return float(self) < float(other)

    def __lt__(self, other):
        if isinstance(other, FixedPrecision) and self.b == other.b:
            return self.m < other.m * other.b ** (other.q - self.q)
        else:
            return float(self) < float(other)

    def __le__(self, other):
        if isinstance(other, FixedPrecision) and self.b == other.b:
            return self.m <= other.m * other.b ** (other.q - self.q)
        else:
            return float(self) <= float(other)

    def __ge__(self, other):
        if isinstance(other, FixedPrecision) and self.b == other.b:
            return self.m >= other.m * other.b ** (other.q - self.q)
        else:
            return float(self) >= float(other)

    def __add__(self, other):
        if isinstance(other, FixedPrecision):
            # The output picks the (q, base, p) tuple which gives larger range for mantissa
            q, b, p = (self.q, self.b, self.p) if self.b ** (self.p + self.q) > other.b ** (other.p + other.q) \
                else (other.q, other.b, other.p)
            if self.b == other.b:
                return FixedPrecision(int(self.m + other.m * other.b ** (other.q - self.q)), q, b, p)
            else:
                m, e = to_standard(float(self) + float(other), b, p) #Normalization
                return FixedPrecision(m, e, b, p)
        else:
            m, e = to_standard(float(self) + float(other), self.b, self.p)
            return FixedPrecision(m, e, self.b, self.p)

    def __radd__(self, other):
        return self + other

    def __sub__(self, other):
        if isinstance(other, FixedPrecision):
            b, p = (self.b, self.p) if self.b ** self.p > other.b ** other.p else (other.b, other.p)
            if self.b == other.b:
                return FixedPrecision(int(self.m - other.m * other.b ** (other.e - self.e)), self.e, b, p)
            else:
                m, e = to_standard(float(self) - float(other), b, p)
                return FixedPrecision(m, e, b, p)
        else:
            m, e = to_standard(float(self) - float(other), self.b, self.p)
            return FixedPrecision(m, e, self.b, self.p)

    def __rsub__(self, other):
        return (self - other) * -1


    def __mul__(self, other):
        if isinstance(other, FixedPrecision):
            b, p = (self.b, self.p) if self.b ** self.p > other.b ** other.p else (other.b, other.p)
            if self.b == other.b:
                return FixedPrecision(self.m * other.m, self.e + other.e, b, p)
            else:
                m, e = to_standard(float(self) * float(other), b, p)
                return FixedPrecision(m, e, b, p)
        else:
            m, e = to_standard(float(self) * float(other), self.b, self.p)
            return FixedPrecision(m, e, self.b, self.p)

    def __rmul__(self, other):
        return self * other

    def __truediv__(self, other):
        if isinstance(other, FixedPrecision):
            b, p = (self.b, self.p) if self.b ** self.p > other.b ** other.p else (other.b, other.p)
            m, e = to_standard(float(self) / float(other), b, p)
            return FixedPrecision(m, e, b, p)
        else:
            m, e = to_standard(float(self) / float(other), self.b, self.p)
            return FixedPrecision(m, e, self.b, self.p)

    def __rtruediv__(self, other):
        ratio = float(other) / float(self)
        if isinstance(other, FixedPrecision):
            b, p = (self.b, self.p) if self.b ** self.p > other.b ** other.p else (other.b, other.p)
            m, e = to_standard(ratio, b, p)
            return FixedPrecision(m, e, b, p)
        else:
            m, e = to_standard(ratio, self.b, self.p)
            return FixedPrecision(m, e, self.b, self.p)

    def __neg__(self):
        return FixedPrecision(-self.m, self.e, self.b, self.p)

    def __repr__(self):
        return f"FloatNumber({self.m}, {self.e}, {self.b}, {self.p})"

    def __str__(self):
        return f"{self.m} × {self.b} ^ {self.e}"
