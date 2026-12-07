# Mathematical Model

## 1. Newtonian Gravitational Model

This project simulates the motion of N bodies interacting through Newtonian gravitational forces.

For two bodies \(i\) and \(j\), the gravitational force acting on body \(i\) is

\[
\mathbf{F}_{ij} =
G\frac{m_i m_j(\mathbf{r}_j-\mathbf{r}_i)}
{|\mathbf{r}_j-\mathbf{r}_i|^3}
\]

where:

- \(G\) is the gravitational constant.
- \(m_i\) and \(m_j\) are the masses.
- \(\mathbf{r}_i\) and \(\mathbf{r}_j\) are their position vectors.

The total acceleration of body \(i\) is

\[
\mathbf{a}_i =
G\sum_{j\ne i}
m_j\frac{\mathbf{r}_j-\mathbf{r}_i}
{|\mathbf{r}_j-\mathbf{r}_i|^3}
\]

Every body interacts gravitationally with every other body.

## 2. Equations of Motion

The system is described by

\[
\frac{d\mathbf{r}_i}{dt}=\mathbf{v}_i
\]

\[
\frac{d\mathbf{v}_i}{dt}=\mathbf{a}_i
\]

These coupled differential equations are solved numerically.

## 3. Numerical Integration Methods

Three numerical integration methods are implemented:

- **Euler:** A first-order method used as a basic comparison.
- **Fourth-order Runge-Kutta (RK4):** A fourth-order method with high accuracy for sufficiently small timesteps.
- **Velocity Verlet:** A second-order, symplectic method particularly useful for long-term orbital simulations.

## 4. Conservation Laws

The simulations are assessed using several physical quantities.

### Total energy

\[
E=K+U
\]

where

\[
K=\frac12\sum_i m_i|\mathbf{v}_i|^2
\]

and

\[
U=-G\sum_{i<j}\frac{m_i m_j}
{|\mathbf{r}_i-\mathbf{r}_j|}
\]

### Linear momentum

\[
\mathbf{P}=\sum_i m_i\mathbf{v}_i
\]

### Angular momentum

\[
\mathbf{L}=\sum_i \mathbf{r}_i\times m_i\mathbf{v}_i
\]

These quantities provide checks on the physical consistency and numerical accuracy of the simulations.

## 5. Numerical Validation

The numerical methods are investigated through:

- Conservation of energy and momentum.
- Comparison of RK4 results with SciPy's `solve_ivp`.
- Timestep convergence tests.
- Comparison of the accuracy of different integration methods.
- Two-body, three-body, gravitational scattering, and simplified Solar System experiments.

## 6. Model Limitations

The model assumes Newtonian gravity and treats bodies as point masses. Relativistic effects, collisions, and non-gravitational forces are not included.

The Solar System experiment uses simplified initial conditions and is intended for numerical demonstration rather than precise astronomical prediction.