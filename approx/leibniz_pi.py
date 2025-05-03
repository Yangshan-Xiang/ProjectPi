from num.RationalNumber import *

def leibniz_pi(num_terms=100):
    """
    A function which uses the famous Leibniz formula to approximate the value of pi.

    Parameters:
        num_terms (int): the number of terms used in the Leibniz formula to approximate pi.

    Returns:
        float: the approximation of the value of pi.
    """
    pi_approx = RationalNumber()
    for k in range(num_terms):
        pi_approx += RationalNumber((-1) ** k, 2 * k + 1)

    return float(pi_approx * 4)

