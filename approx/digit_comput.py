import num.RationalNumber as RN
import math

def digit_comput_pi(num_terms):
    '''
    This function will use the Bailey–Borwein–Plouffe formula to approximate pi

    Parameters:
    num_terms: the number of terms used in the infinite series to approximate pi

    Outputs:
    approx: approximation of pi
    error: the absolute difference of math.pi and approx
    '''


    approx = RN()
    for k in range(num_terms):
        approx += RN(1, 16**k) * (
            RN(4, 8*k+1) - RN(2, 8*k+4) + RN(1, 8*k+5) - RN(1, 8*k+6)
            )

    return approx, abs(approx - math.pi)