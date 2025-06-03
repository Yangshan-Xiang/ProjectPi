from auxili.utils import *



# Use two integers mantissa and exponent to represent floats and do the arithmetics to reduce
# the floating-point representation error in python (like 0.1 + 0.1 + 0.1 != 0.3), since integers in python have
# infinite accuracy, therefore, compared to the build-in class, the only thing that might cause
# representation error using our custom class is the given precision
class FloatNumber:
    """
    A class to represent floating point numbers to reduce the representation error.

    Args:
        mantissa (int): Mantissa part of the number.
        exponent (int): Exponent part of the number.
        base (int): The base of the number system.
        precision (int): Precision of the number.
    """
    # Even if the base is not 10, all the four components are still written in base-10 for simplicity
    def __init__(self, mantissa: int, exponent: int, base:int=10, precision:int=3):
        if (not isinstance(mantissa, int) or not isinstance(exponent, int)
                or not isinstance(base, int) or not isinstance(precision, int)):
            raise TypeError("Mantissa, exponent, base and precision must be integers.")
        if base < 2:
            raise ValueError("Base must be greater than 1.")
        if precision < 1:
            raise ValueError("Precision must be greater than 0.")

        self.b = base
        self.p = precision # The maximum number of digits (according to the base) for mantissa

        # Normalization:
        # Round the numbers which their mantissa have more digits than the given precision
        while not abs(mantissa) < base ** precision:
            mantissa = round(mantissa / base) # Surprisingly this works for rounding numbers of any base
            exponent += 1
        self.m = mantissa
        self.e = exponent

    def __float__(self):
        # value = mantissa * base^exponent
        return float(self.m * self.b ** self.e)

    def __eq__(self, other):
        if isinstance(other, FloatNumber) and self.b == other.b:
            return self.m == other.m * other.b ** (other.e - self.e)
        else:
            return float(self) == float(other)

    def __gt__(self, other):
        if isinstance(other, FloatNumber) and self.b == other.b:
            return self.m > other.m * other.b ** (other.e - self.e)
        else:
            return float(self) < float(other)

    def __lt__(self, other):
        if isinstance(other, FloatNumber) and self.b == other.b:
            return self.m < other.m * other.b ** (other.e - self.e)
        else:
            return float(self) < float(other)

    def __le__(self, other):
        if isinstance(other, FloatNumber) and self.b == other.b:
            return self.m <= other.m * other.b ** (other.e - self.e)
        else:
            return float(self) <= float(other)

    def __ge__(self, other):
        if isinstance(other, FloatNumber) and self.b == other.b:
            return self.m >= other.m * other.b ** (other.e - self.e)
        else:
            return float(self) >= float(other)

    def __add__(self, other):
        if isinstance(other, FloatNumber):
            # The output picks the (base, precision) pair which gives large range for mantissa
            b, p = (self.b, self.p) if self.b ** self.p > other.b ** other.p else (other.b, other.p)
            if self.b == other.b:
                # To avoid float numbers
                if self.e >= other.e:
                    return FloatNumber(int(other.m + self.m * self.b ** (self.e - other.e)), other.e, b, p)
                else:
                    return FloatNumber(int(self.m + other.m * other.b ** (other.e - self.e)), self.e, b, p)
            else:
                m, e = to_standard(float(self) + float(other), b, p) #Normalization
                return FloatNumber(m, e, b, p)
        else:
            m, e = to_standard(float(self) + float(other), self.b, self.p)
            return FloatNumber(m, e, self.b, self.p)

    def __radd__(self, other):
        return self + other

    def __sub__(self, other):
        if isinstance(other, FloatNumber):
            b, p = (self.b, self.p) if self.b ** self.p > other.b ** other.p else (other.b, other.p)
            if self.b == other.b:
                # To avoid float numbers
                if self.e >= other.e:
                    return FloatNumber(int(self.m * self.b ** (self.e - other.e) - other.m), other.e, b, p)
                else:
                    return FloatNumber(int(self.m - other.m * other.b ** (other.e - self.e)), self.e, b, p)
            else:
                m, e = to_standard(float(self) - float(other), b, p)
                return FloatNumber(m, e, b, p)
        else:
            m, e = to_standard(float(self) - float(other), self.b, self.p)
            return FloatNumber(m, e, self.b, self.p)

    def __rsub__(self, other):
        return (self - other) * -1

    def __abs__(self):
        return FloatNumber(abs(self.m), self.e, self.b, self.p)

    def __mul__(self, other):
        if isinstance(other, FloatNumber):
            b, p = (self.b, self.p) if self.b ** self.p > other.b ** other.p else (other.b, other.p)
            if self.b == other.b:
                return FloatNumber(self.m * other.m, self.e + other.e, b, p)
            else:
                m, e = to_standard(float(self) * float(other), b, p)
                return FloatNumber(m, e, b, p)
        else:
            m, e = to_standard(float(self) * float(other), self.b, self.p)
            return FloatNumber(m, e, self.b, self.p)

    def __rmul__(self, other):
        return self * other

    def __truediv__(self, other):
        if isinstance(other, FloatNumber):
            b, p = (self.b, self.p) if self.b ** self.p > other.b ** other.p else (other.b, other.p)
            m, e = to_standard(float(self) / float(other), b, p)
            return FloatNumber(m, e, b, p)
        else:
            m, e = to_standard(float(self) / float(other), self.b, self.p)
            return FloatNumber(m, e, self.b, self.p)

    def __rtruediv__(self, other):
        ratio = float(other) / float(self)
        if isinstance(other, FloatNumber):
            b, p = (self.b, self.p) if self.b ** self.p > other.b ** other.p else (other.b, other.p)
            m, e = to_standard(ratio, b, p)
            return FloatNumber(m, e, b, p)
        else:
            m, e = to_standard(ratio, self.b, self.p)
            return FloatNumber(m, e, self.b, self.p)

    def __neg__(self):
        return FloatNumber(-self.m, self.e, self.b, self.p)

    def __repr__(self):
        return f"FloatNumber({self.m}, {self.e}, {self.b}, {self.p})"

    def __str__(self):
        return f"{self.m} × {self.b} ^ {self.e}"
