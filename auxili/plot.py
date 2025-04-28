import numpy as np
import matplotlib.pyplot as plt
from approx.leibniz_pi import *

def plot_leibniz_pi(num_terms=100):
    """
    A function to demonstrate the result of using Leibniz formula to approximate the value of pi.

    Parameters:
        num_terms (int): the number of terms used in the Leibniz formula to approximate pi.

    Returns:

    """
    x = np.arange(1, num_terms+1)
    y = []
    for i in range(1, num_terms+1):
        y.append(leibniz_pi(i))

    plt.plot(x, y, marker='o', linestyle='-', color='b')
    plt.axhline(np.pi, color='g', linestyle='--', label='np.pi')
    plt.legend(loc='upper right')
    plt.title("Approximation of π with Leibniz Formula", fontsize=12)
    plt.xlabel("Number of terms", fontsize=12)
    plt.ylabel("Approximation", fontsize=12)
    plt.show()

