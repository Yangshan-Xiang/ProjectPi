import matplotlib.pyplot as plt
import math


def ramanujan_pi(n_terms=1):
    total = 0
    for k in range(n_terms):
        numerator = math.factorial(4 * k) * (1103 + 26390 * k)
        denominator = (math.factorial(k) ** 4) * (396 ** (4 * k))
        total += numerator / denominator
    factor = (2 * math.sqrt(2)) / 9801
    return 1 / (factor * total)
    terms=list(range(1,10))
    approximations = [ramanujan_pi(n) for n in terms]

    plt.figure(figsize=(10, 6))
    plt.plot(terms, approximations, marker='o', label="Ramanujan π Approximation")
    plt.axhline(y=math.pi, color='red', linestyle='--', label='Actual π')
    plt.title("Approximation of π using Ramanujan's Series")
    plt.xlabel("Number of Terms")
    plt.ylabel("Estimated π")
    plt.legend()
    plt.grid(True)
    plt.show()


