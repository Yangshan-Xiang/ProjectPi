import math


def polygon_pi(precision=1e-5):
    """
    A function to approximate the value of pi by an inscribed polygon of a radius-1 circle.

    Parameters:
        precision (float): the precision of the approximation which is measured as the absolute
        difference between the approximation and math.pi.

    Returns:
        float: the approximation of the value of pi.
    """
    if precision < 1e-8:
        raise ValueError("the precision must be greater than or equal to 1e-8")

    side_length = math.sqrt(2)  # Starts with an inscribed square
    num_sides = 4

    while abs(side_length * num_sides / 2 - math.pi) > precision:
        side_length = math.sqrt(2 - 2 * math.sqrt(1 - side_length ** 2 / 4))
        num_sides = num_sides * 2

    return side_length * num_sides / 2


