import numpy as np
import matplotlib.pyplot as plt
from approx.leibniz_pi import *
from approx.polygon_pi import polygon_pi_iter


def plot_leibniz_pi(num_terms=100):
    """
    A function to demonstrate the result of leibniz_pi().

    Parameters:
        num_terms (int): the number of terms.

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

def plot_polygon_pi_iter(num_iters=10):
    """
    A function to demonstrate the result of polygon_pi().

    Parameters:
        num_iters (int): the number of iterations.

    Returns:

    """
    x = np.arange(num_iters)
    y = []
    for i in range(num_iters):
        y.append(polygon_pi_iter(i))

    plt.plot(x, y, marker='o', linestyle='-', color='b')
    plt.axhline(np.pi, color='g', linestyle='--', label='np.pi')
    plt.legend(loc='lower right')
    plt.title("Approximation of π with Polygon", fontsize=12)
    plt.xlabel("Number of sides", fontsize=12)
    xtick_labels = 2 ** (x + 2)
    plt.xticks(ticks=x, labels=xtick_labels)
    plt.ylabel("Approximation", fontsize=12)
    plt.show()
