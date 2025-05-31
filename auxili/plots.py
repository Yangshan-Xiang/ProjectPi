import numpy as np
import matplotlib.pyplot as plt
from approx.leibniz_pi import *
from approx.polygon_pi import polygon_pi_iter
import time

def plot_leibniz(num_terms=100):
    """
    A function to demonstrate the result of leibniz_pi().

    Parameters:
        num_terms (int): the number of terms.
    """
    x = np.arange(1, num_terms+1)
    y = []
    error = []

    running_time = []
    for i in range(1, num_terms+1):
        start = time.time()
        y.append(leibniz_pi(i))
        end = time.time()
        running_time.append(end - start)
        error.append(abs(leibniz_pi(i) - np.pi))

    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    axes[0].plot(x, y, marker='o', linestyle='-', color='b')
    axes[0].axhline(np.pi, color='g', linestyle='--', label='np.pi')
    axes[0].legend(loc='upper right')
    axes[0].set_title("Approximation of π (Leibniz Formula)", fontsize=16)
    axes[0].set_xlabel("Number of terms", fontsize=10)
    axes[0].set_ylabel("Approximation", fontsize=10)


    axes[1].plot(x, error, marker='o', linestyle='-', color='r')
    axes[1].set_title("Approximation Error", fontsize=16)
    axes[1].set_xlabel("Number of terms", fontsize=10)
    axes[1].set_ylabel("Error", fontsize=10)

    axes[2].plot(x, running_time, marker='o', linestyle='-', color='y')
    axes[2].set_title("Running time", fontsize=16)
    axes[2].set_xlabel("Number of terms", fontsize=10)
    axes[2].set_ylabel("Seconds", fontsize=10)

    plt.tight_layout()
    plt.show()

    # Using more terms
    for i in range(1, 5):
        start = time.time()
        approx = leibniz_pi(10 ** i)
        end = time.time()
        error = abs(approx - np.pi)
        print(f'{10 ** i:5d} terms, approx: {approx:.6f}, '
              f'error: {error:.6f}, running time: {end - start:.6f} s')


def plot_polygon(num_iters=10):
    """
    A function to demonstrate the result of polygon_pi().

    Parameters:
        num_iters (int): the number of iterations.
    """
    x = np.arange(num_iters)
    y = []
    error = []
    running_time = []
    for i in range(num_iters):
        start = time.time()
        y.append(polygon_pi_iter(i))
        end = time.time()
        error.append(abs(polygon_pi_iter(i) - np.pi))
        running_time.append(end - start)


    fig, axes = plt.subplots(1, 3, figsize=(15, 5))

    axes[0].plot(x, y, marker='o', linestyle='-', color='b')
    axes[0].axhline(np.pi, color='g', linestyle='--', label='np.pi')
    axes[0].legend(loc='lower right')
    axes[0].set_title("Approximation of π (Polygon)", fontsize=16)
    xtick_labels = 2 ** (x + 2)
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(xtick_labels)
    axes[0].set_xlabel("Number of sides", fontsize=10)
    axes[0].set_ylabel("Approximation", fontsize=10)

    axes[1].plot(x, error, marker='o', linestyle='-', color='r')
    axes[1].set_title("Approximation Error", fontsize=16)
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(xtick_labels)
    axes[1].set_xlabel("Number of sides", fontsize=10)
    axes[1].set_ylabel("Error", fontsize=10)

    axes[2].plot(x, running_time, marker='o', linestyle='-', color='y')
    axes[2].set_title("Running time", fontsize=16)
    axes[2].set_xticks(x)
    axes[2].set_xticklabels(xtick_labels)
    axes[2].set_xlabel("Number of sides", fontsize=10)
    axes[2].set_ylabel("Seconds", fontsize=10)

    plt.tight_layout()
    plt.show()

    for i in range(12):
        start = time.time()
        approx = polygon_pi_iter(i)
        end = time.time()
        error = abs(approx - np.pi)
        print(f'{2 ** (i + 2):4d} sides, approx: {approx:.10f}, '
              f'error: {error:.10f}, running time: {end - start:.6f} s')