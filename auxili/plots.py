import numpy as np
import matplotlib.pyplot as plt
from approx.leibniz_pi import *
from approx.polygon_pi import polygon_pi_iter
from approx.monte_carlo_pi import *
import time
import math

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


# For the Monte Carlo method, we will have two plots: 
# one for the accuracy and one to address the random nature of the method
# aside from analysis plot, we will have an additional plot for illustration
def plot_montecarlo(num_points):
    """
    A function to demonstrate the result of estimate_pi().
    To plot the Monte Carlo pi approximation method convergence
    over different number of points (sample sizes)

    Parameters:
        num_points (int): the number of points to generate.

    Returns:
        3 plots of accuracy, error and running time
    """
    pi_estimates = []
    errors = []
    running_times = []

    for n in num_points:
        start = time.time()
        pi_est = monte_carlo_pi_approx(num_points=n)
        elapsed_time = time.time() - start

        pi_estimates.append(pi_est)
        errors.append(abs(pi_est - np.pi))
        running_times.append(elapsed_time)

    fig,(ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 5)) #create subplots

    ## Plot 1: Pi Approximation vs Number of Points
    ax1.plot(num_points, pi_estimates, marker='o', linestyle='-', color='b')
    # Logarithmic scale for x-axis, to make the points more evenly spaced
    ax1.set_xscale('log') 
    # Add line to show the target value
    ax1.axhline(np.pi, color='g', linestyle='--', label="True π")
    # Labelling
    ax1.set_title("Approximation of π (Monte-Carlo)", fontsize=16)
    ax1.set_xlabel("Number of Points", fontsize=10)
    ax1.set_ylabel("π Approximation", fontsize=10)
    ax1.legend(loc='upper right')
    ax1.grid(True)

    ## Plot 2: Absolute Error vs Number of Points
    ax2.plot(num_points, errors, marker='o', linestyle='-', color='r')
    # Set both axes to logarithmic scale
    ax2.set_xscale('log')
    ax2.set_yscale('log')
    # Labelling
    ax2.set_title("Absolute Error (Monte-Carlo)", fontsize=16)
    ax2.set_xlabel("Number of Points", fontsize=10)
    ax2.set_ylabel("Absolute Error", fontsize=10)
    ax2.set_title("Absolute Error", fontsize=16)
    ax2.grid(True)

    ## Plot 3: Running Time vs Number of Points
    ax3.plot(num_points, running_times, marker='o', linestyle='-', color='y')
    # Set both axes to logarithmic scale
    ax3.set_xscale('log')
    ax3.set_yscale('log')
    # Labelling
    ax3.set_title("Runtime", fontsize=16)
    ax3.set_xlabel("Number of Points", fontsize=10)
    ax3.set_ylabel("Running Time (seconds)", fontsize=10)
    ax3.grid(True)

    plt.tight_layout()
    plt.show()

    # Print results
    for n in [10, 100, 1000, 10000, 100000, 1000000]:
        start = time.time()
        pi_est = float(monte_carlo_pi_approx(num_points=n))
        elapsed_time = time.time() - start
        error = abs(pi_est- np.pi)
        print(f'N={n} points, approx: {pi_est:.10f}, '
              f'error: {error:.10f}, running time: {elapsed_time:.6f} s')

def plot_montecarlo_multiple_trials(num_trials=50, num_points=10000):
    """
    A function to show variability of the Monte Carlo method
    across multiple runs.

    Parameters:
        num_trials (int): the number of trials.
        num_points (int): the number of points to generate.
    
    Returns:
        A histogram of all the different estimated values of π.
    """
    num_trials = 50
    estimates = []

    for i in range(num_trials):
        pi_est = float(monte_carlo_pi_approx(num_points=num_points))
        estimates.append(pi_est)

    plt.figure()
    plt.hist(estimates, bins='auto', edgecolor='black')
    # Add line to show average of the estimated values
    plt.axvline(x=np.mean(estimates), color='r', linestyle='--', label="Mean Estimate")
    # Add line to show target value
    plt.axvline(x=np.pi, color='g', linestyle='--', label="True π")
    # Labelling
    plt.xlabel("π Estimate")
    plt.ylabel("Frequency")
    plt.title(f"Distribution of π Estimates across {num_trials} Monte Carlo approximations")
    plt.legend()
    plt.grid(True, alpha=0.4)
    plt.show()

def illustrate_montecarlo(num_points = [10, 100, 1000, 10000, 100000, 1000000]):
    """
    A function to visually demonstrate the Monte-Carlo method.
 
    Parameters:
         num_points (list): a list of the number of points to generate.
    """
    ##########################################################################
    # CODE CITATION
    # TITLE: Monte Carlo Method to calculate Pi
    # AUTHOR: Kazi Abu Rousan
    # DATE: 25 August 2022
    # VERSION: N/A
    # AVAILABILITY: https://www.cheenta.com/monte-carlo-method-to-calculate-pi/
    ##########################################################################
    fig, ax = plt.subplots(2, 3, figsize=(15, 10))
    
    for i, n in enumerate(num_points):
        x = np.random.uniform(-1, 1, n)
        y = np.random.uniform(-1, 1, n)
        
        pi_approximation = monte_carlo_pi_approx(num_points=n)
        
        # Get current subplot
        current_ax = ax[i//3, i%3]
        
        current_ax.scatter(x, y, color='k', alpha=0.6, s=2) #plot the points
        
        circle = plt.Circle((0, 0), radius=1, fill=True, color='c', alpha=0.3)
        circle_border = plt.Circle(
            (0, 0), radius=1, fill=False, color='c', linewidth=2)
        current_ax.add_patch(circle)
        current_ax.add_patch(circle_border)
        
        # Plot properties and labels
        current_ax.set_xlim(-1.01, 1.01)
        current_ax.set_ylim(-1.01, 1.01)
        current_ax.set_aspect('equal')
        
        stats = print_pi_approximations(pi_approximation)
        title = f"N = {n:,} points\n{stats}"
        current_ax.set_title(title)
    
    plt.tight_layout()
    plt.show()


        


    
    



def ramanujan_pi(n_terms=1):
    total = 0
    for k in range(n_terms):
        numerator = math.factorial(4 * k) * (1103 + 26390 * k)
        denominator = (math.factorial(k) ** 4) * (396 ** (4 * k))
        total += numerator / denominator
    factor = (2 * math.sqrt(2)) / 9801
    return 1 / (factor * total)


def visualize():
    print("Visualisierung der Ramanujan-Methode")

    terms = list(range(1, 10))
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

visualize()








    


    