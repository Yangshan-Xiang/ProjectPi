def greatest_common_divisor(a:int, b:int) -> int:
    """
    A function to find the greatest common divisor of a and b using the Euclidean algorithm.

    Args:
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
        return abs(a)

def to_standard(value, precision:int=3, base:int=10):
    """
    A function to convert a number to its standard form by computing its mantissa and exponent.

    Args:
        value: The value of the target number.
        base (int): Then base of the number system.
        precision (int): The maximum number of digits allowed for the mantissa.

    Returns:
        tuple[int, int]: The mantissa and exponent.
    """
    mantissa = value
    exponent = 0

    if value == 0:
        return 0, 0

    while abs(mantissa) < base ** precision:
        mantissa *= base
        exponent -= 1

    while abs(mantissa) >= base ** precision:
        mantissa /= base
        exponent += 1

    return round(mantissa), exponent

def to_fraction(value, digits:int=5):
    """
    A function to convert a number to its fractional form by computing its numerator and denominator.

    Args:

    Returns:

    """
    value = round(float(value), digits)
    s = str(value)
    integer_part, fractional_part = s.split(".")
    numerator = int(integer_part + fractional_part)
    denominator = 10 ** len(fractional_part)

    return numerator, denominator
