# N-Body Dynamics Simulator

A Python-based computational physics project for simulating gravitational interactions between multiple bodies using Newtonian mechanics and numerical integration.

## Overview

This project implements an N-body gravitational simulator for modelling systems in two and three spatial dimensions. It investigates the accuracy and stability of numerical integration methods through conservation laws, convergence studies, and comparisons with independent numerical solutions.

The project is developed as an exploration of computational methods in classical mechanics.

## Physical Model

The simulator uses Newton's law of universal gravitation:

\[
\mathbf{F}_{ij} =
G\frac{m_i m_j}{|\mathbf{r}_j-\mathbf{r}_i|^3}
(\mathbf{r}_j-\mathbf{r}_i)
\]

The equations of motion are integrated numerically for all bodies in the system.

## Numerical Methods

The simulator currently implements integration methods from Mark Newman's Computational Physics

- **Euler Method:** a first-order explicit integration method.
- **Fourth-order Runge-Kutta (RK4):** a fourth-order explicit integration method.
- **Velocity Verlet:** a second-order symplectic integration method.

The methods are compared in terms of accuracy, energy conservation, and long-term behaviour.

## Validation and Numerical Experiments

The simulator has been investigated using:

1. Two-body orbital dynamics.
2. Long-term energy conservation comparisons.
3. Numerical convergence studies.
4. Comparison of RK4 against SciPy's `solve_ivp`.
5. The periodic three-body figure-eight orbit.
6. Gravitational scattering.
7. A simplified Sun-Earth-Jupiter system.

Automated tests cover force calculations, energy, momentum, and numerical integration.

## Technologies

- Python
- NumPy
- SciPy
- Matplotlib
- pytest

## Installation

Clone the repository and navigate into the project directory.

Install the project and its dependencies:

```bash
python -m pip install -e .
```

Run the test suite:

```bash
python -m pytest -v
```

## Running Experiments

Experiments are provided in the `experiments/` directory.

For example:

```bash
python experiments/three_body_figure_eight.py
```

## Project Structure

```text
nbody-dynamics/
├── src/
│   └── nbody/
│       ├── forces.py
│       ├── equations.py
│       ├── simulation.py
│       ├── integrators/
│       ├── analysis/
│       └── visualization/
├── experiments/
├── tests/
├── results/
└── README.md
```

## Limitations

The current implementation uses Newtonian gravity and fixed timesteps. Relativistic effects, collisions, and adaptive timestep integration aren't included.

## Future Work

Potential extensions include:

- Three-dimensional orbital simulations.
- Improved numerical error analysis.
- Adaptive timestep integration.
- More extensive planetary-system simulations.
- Trajectory animations and additional diagnostics.

## Author

Developed as an independent computational physics project.