import math

def ramanujan_pi(n_terms=1):
    """
    Approximate π using Ramanujan's series.
    n_terms: number of terms to use in the approximation.
    Returns a float approximation of π.
    """
    total = 0
    for k in range(n_terms):
        numerator = math.factorial(4 * k) * (1103 + 26390 * k)
        denominator = (math.factorial(k) ** 4) * (396 ** (4 * k))
        total += numerator / denominator
    factor = (2 * math.sqrt(2)) / 9801
    return 1 / (factor * total)

 