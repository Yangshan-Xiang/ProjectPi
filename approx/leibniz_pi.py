from num.RationalNumber import *

def leibniz_pi(num_terms=5):
    """
    A function which uses the famous Leibniz formula to approximate the value of pi.

    Parameters:
        num_terms (int): the number of terms to approximate.

    Returns:


    """
    pi_approx = RationalNumber()
    for k in range(num_terms):
        pi_approx += RationalNumber((-1) ** k, 2 * k + 1)

    return pi_approx * 4

