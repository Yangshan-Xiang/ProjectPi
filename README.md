# Project Pi: $\pi$ Approximation Methods
A Python implementation of various methods to approximate the value of $\pi$, using customly constructed number classes.

![Pipeline Status](https://gitlab.gwdg.de/zeynep.metinkale/projectpi/badges/main/pipeline.svg?ignore_skipped=True)
![Python](https://img.shields.io/badge/python-3.12-blue)
![Tests](https://img.shields.io/badge/tests-passing-brightgreen)


## Project Overview
This project starts with defining and implementing custom and fully functional classes that approximate the following numbers, instead of using Python's built in classes for the sake of improving precision:
1. Rational Numbers
2. Floating-Point Numbers
3. Fixed Precision Numbers

This project then uses these functions, abd implements and compares different algorithms for approximating $\pi$, such as:
1. Leibniz Series
2. Archimedes' Polygon Method 
3. Monte Carlo Method
4. BBP (Bailey-Borwein-Plouffe) Formula
5. Ramanujan's Series

The explanations of these methods, along with the results, analysis and comparison can be found in the Demo.ipynb file.

### Features
- Custom number class implementations
- Comprehensive unit testing
- Multiple $\pi$ approximation algorithms
- Visualisation of results
- Performance comparison between methods
- Descriptive Jupyter notebook demonstrations


## Installation
### Pre-requisites:
- Python 3.8+

The following libraries:
- unittest
- math
- time
- matplotlib.pylot
- numpy

### Setup:
```bash
git clone https://gitlab.gwdg.de/yangshan.xiang/projectpi.git
cd projectpi
python -m pytest tests.py  # Run tests to verify installation
```

## Usage
### Running Tests
``` bash
python tests.py
```

### Basic Examples
```python
from approx.polygon_pi import *
from approx.monte_carlo_pi import *

print("Monte Carlo approximation results:")
monte_carlo_pi_approx(num_points=10000, base=10, precision=16, verbose=True)

print("Polygon approximation results:")
pi_polygon = polygon_pi(precision=1e-5)
print(f"π ≈ {pi_polygon}")
```
For the results of all of the methods please see the Jupyter notebook Demo.ipynb; which contains the explanation of the project and methods, a detailed analysis and demonstration of each method, with visualization and comparisons.

### Example Results
Comparison of the sample size and runtime required to reach an error of around 0.001:
```markdown
|  Algorithm  |  Sample Size  | Approximation |   Error   |  Runtime  |
|-------------|---------------|---------------|-----------|-----------|
|   Leibniz   | 1,000 terms   | 3.140593      | 0.0010000 | 0.188270s |
|   Polygon   | 64 sides      | 3.140331      | 0.0012615 | 0.000003s |
| Monte Carlo | 1,000,000 pts | 3.142000      | 0.0014126 | 32.73590s |
|     BBP     |  |  |  |  |
|  Ramanujan  |  |  |  |  |
```

### Structure
```markdown
projectpi/
├── approx/     # Folder containing pi approximation methods
│   ├── digit_comput.py     # BBP formula implementation (and plotting)
│   └── leibniz_pi.py       # Leibniz series implementation
│   └── monte_carlo_pi.py   # Monte Carlo implementation
│   └── polygon_pi.py       # Polygon method implementation
├── auxili/
│   ├── plots.py    # Plotting functions for Leibniz, Polygon and Monte Carlo methods
│   └── utils.py    # Additional functions utilised in implementations
├── num/        # Folder containing custom number classes
│   ├── FixedPrecision.py    # Fixed precision numbers class implementation
│   └── FloatNumber.py       # Floating-point numbers class implementation
│   └── RationalNumber.py    # Rational numbers class implementation
├── pic/
│   ├── polygon.jpg     # Visual to be used in the final report
├── .gitignore
├── .gitlab-ci.yml
├── Demo.ipynb         # Final report
├── README.md          # This file
└── tests.py           # unittests
```

## Authors and acknowledgment
Authored by the students Yangshan Xiang, Zeynep Metinkale, Christeen Ebid and Kiumars Goudarzi; with the assistance and supervision of Abdul Halim and Dr. Igor Voulis.

## License
This project is developed for educational purposes as part of the Scientific Computing practical course at Göttingen University.


