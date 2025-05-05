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
        return a

def mantissa_exponent(value, base:int=10, precision:int=3):
    """
    A function to compute the mantissa and exponent of a number according to
    the base and precision.

    Args:
        value: The value of the target number.
        base (int): Then base of the number system.
        precision (int): The maximum number of digits allowed for the mantissa.

    Returns:
        tuple[int, int]: The mantissa and the exponent.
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
