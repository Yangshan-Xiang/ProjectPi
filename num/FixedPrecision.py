class FixedPrecision:
    """
    A class to represent fixed point numbers to carry out deterministic calculations.

    Args:
        mantissa (int): Mantissa part of the number.
        q (int): The number of fractional digits.
        base (int): The base of the number system.
        p (int): The maximum number of integer digits.
    """
    def __init__(self, mantissa:int, q:int=2, base:int=10, p:int=3):
        if (not isinstance(mantissa, int) or not isinstance(q, int)
                or not isinstance(base, int) or not isinstance(p, int)):
            raise TypeError("Mantissa, exponent, base and precision must be integers.")
        if base < 2:
            raise ValueError("Base must be greater than 1.")
        if p < 1:
            raise ValueError("p must be greater than 0.")
        if q < 0:
            raise ValueError("q must be greater than or equal to 0.")
        if mantissa < 1 - base ** (p + q) or mantissa > base ** (p + q) - 1:
            raise ValueError(f"Mantissa must be integer between {1 - base ** (p + q)} and {base ** (p + q) - 1}.")

        self.b = base
        self.p = p
        self.m = mantissa
        self.q = q

    def __float__(self):
        # value = mantissa * base ^ -q
        return float(self.m * self.b ** -self.q)

    def __eq__(self, other):
        if isinstance(other, FixedPrecision) and self.b == other.b: # No representation error
            return self.m == other.m * other.b ** (self.q - other.q)
        else: # Representation error might occur
            return float(self) == float(other)

    def __gt__(self, other):
        if isinstance(other, FixedPrecision) and self.b == other.b:
            return self.m > other.m * other.b ** (self.q - other.q)
        else:
            return float(self) < float(other)

    def __lt__(self, other):
        if isinstance(other, FixedPrecision) and self.b == other.b:
            return self.m < other.m * other.b ** (self.q - other.q)
        else:
            return float(self) < float(other)

    def __le__(self, other):
        if isinstance(other, FixedPrecision) and self.b == other.b:
            return self.m <= other.m * other.b ** (self.q - other.q)
        else:
            return float(self) <= float(other)

    def __ge__(self, other):
        if isinstance(other, FixedPrecision) and self.b == other.b:
            return self.m >= other.m * other.b ** (self.q - other.q)
        else:
            return float(self) >= float(other)

    def __add__(self, other):
        if isinstance(other, FixedPrecision):
            if self.b == other.b: # No rounding error when calculating with FixedPrecision numbers
                # that share the same base
                p = max(self.p, other.p) # Pick the higher precision
                if self.q >= other.q:
                    return FixedPrecision(int(self.m + other.m * other.b ** (self.q - other.q)), self.q, self.b, p)
                else:
                    return FixedPrecision(int(other.m + self.m * self.b ** (other.q - self.q)), other.q, self.b, p)
            else:
                raise ValueError("Operands must have the same base.")
        else: # Rounding error occurs when calculating with numbers that are not FixedPrecision
            m = round((float(self) + other) * self.b ** self.q)
            return FixedPrecision(m, self.q, self.b, self.p)

    def __radd__(self, other):
        return self + other

    def __sub__(self, other):
        if isinstance(other, FixedPrecision):
            if self.b == other.b:
                p = max(self.p, other.p)
                if self.q >= other.q:
                    return FixedPrecision(int(self.m - other.m * other.b ** (self.q - other.q)), self.q, self.b, p)
                else:
                    return FixedPrecision(int(self.m * self.b ** (other.q - self.q) - other.m ), other.q, self.b, p)
            else:
                raise ValueError("Operands must have the same base.")
        else:
            m = round((float(self) - other) * self.b ** self.q)
            return FixedPrecision(m, self.q, self.b, self.p)

    def __rsub__(self, other):
        return (self - other) * -1


    def __mul__(self, other):
        if isinstance(other, FixedPrecision):
            if self.b == other.b:
                p = max(self.p, other.p)
                return FixedPrecision(self.m * other.m, self.q + other.q, self.b, p)
            else:
                raise ValueError("Operands must have the same base.")
        else:
            m = round(float(self) * other * self.b ** self.q)
            return FixedPrecision(m, self.q, self.b, self.p)

    def __rmul__(self, other):
        return self * other

    def __truediv__(self, other):
        # Rounding error is inevitable for division
        if isinstance(other, FixedPrecision):
            if self.b == other.b:
                p = max(self.p, other.p)
                q = max(self.q, other.q)
                m = round(float(self) / float(other) * self.b ** q)
                return FixedPrecision(m, q, self.b, p)
            else:
                raise ValueError("Operands must have the same base.")
        else:
            m = round(float(self) / other * self.b ** self.q)
            return FixedPrecision(m, self.q, self.b, self.p)

    def __rtruediv__(self, other):
        if isinstance(other, FixedPrecision):
            if self.b == other.b:
                p = max(self.p, other.p)
                q = max(self.q, other.q)
                return FixedPrecision(round(float(other) / float(self) * self.b ** q), q, self.b, p)
            else:
                raise ValueError("Operands must have the same base.")
        else:
            m = round(other / float(self) * self.b ** self.q)
            return FixedPrecision(m, self.q, self.b, self.p)

    def __neg__(self):
        return FixedPrecision(-self.m, self.q, self.b, self.p)

    def __repr__(self):
        return f"FixedPrecision({self.m}, {self.q}, {self.b}, {self.p})"

    def __str__(self):
        return f"{self.m} × {self.b} ^ {-self.q}"
