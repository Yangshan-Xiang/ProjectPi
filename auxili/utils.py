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

def to_standard(number, base:int=10, digits:int=3):
    """
    A function to convert a number to its standard form by computing its mantissa and exponent.

    Args:
        number: The target number.
        base (int): Then base of the number system.
        digits (int): The maximum number of digits allowed for the mantissa.

    Returns:
        tuple[int, int]: The mantissa and exponent.
    """
    mantissa = number
    exponent = 0

    if number == 0:
        return 0, 0

    while abs(mantissa) < base ** digits:
        mantissa *= base
        exponent -= 1

    while abs(mantissa) >= base ** digits:
        mantissa = round(mantissa / base)
        exponent += 1

    return mantissa, exponent

def to_fraction(number, digits:int=5):
    """
    A function to convert a number to its fractional form by computing its numerator and denominator.

    Args:
        number: The target number.
        digits (int): The digits for rounding.

    Returns:
        tuple[int, int]: The numerator and denominator.

    """
    number = round(float(number), digits)
    s = str(number)
    integer_part, fractional_part = s.split(".")
    numerator = int(integer_part + fractional_part)
    denominator = 10 ** len(fractional_part)

    return numerator, denominator

