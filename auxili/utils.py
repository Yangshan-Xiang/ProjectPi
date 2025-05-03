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