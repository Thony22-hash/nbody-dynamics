# Numerical Validation and Results

## 1. Conservation of Energy and Momentum

The conservation properties of the numerical methods were examined using isolated gravitational systems.

For the three-body figure-eight simulation, the initial and final total energies were:

- Initial energy: -1.2871419917663258
- Final energy: -1.2871419917663616
- Relative energy error: 2.78 × 10⁻¹⁴

The total linear momentum also remained approximately zero throughout the simulation.

These results indicate excellent numerical conservation over the simulated orbit.

## 2. Integration Accuracy

The RK4 and velocity Verlet methods were compared using a two-body orbital simulation.

The maximum relative energy errors measured over the simulation were:

| Method | Maximum relative energy error |
|---|---:|
| RK4 | 1.97 × 10⁻⁹ |
| Velocity Verlet | 1.00 × 10⁻⁸ |

Both methods produced small energy errors. RK4 gave a smaller error for this particular simulation, while velocity Verlet offers the advantage of symplectic integration.

## 3. Convergence Analysis

The numerical order of accuracy was estimated by reducing the time step.

The measured convergence orders were:

| Method | Estimated order | Expected order |
|---|---:|---:|
| RK4 | 4.326 | 4 |
| Velocity Verlet | 1.988 | 2 |

The results are consistent with the theoretical orders of the methods.

## 4. Comparison with SciPy

The RK4 implementation was compared against an independent numerical solution obtained using SciPy's `solve_ivp`.

The maximum difference in position between the two solutions was approximately:

\[
9.98\times10^{-9}.
\]

This provides an independent check of the implementation.

## 5. Gravitational Scattering

A two-body gravitational scattering experiment was performed to investigate the deflection of a moving body by a more massive body.

For the selected initial conditions, the scattering angle was approximately:

\[
-137.76^\circ.
\]

The relative energy error was approximately:

\[
6.80\times10^{-10}.
\]

A time-step convergence experiment also showed decreasing energy error as the time step was reduced.

## 6. Simplified Solar System

A simplified Sun–Earth–Jupiter system was simulated using astronomical units:

- Distance: astronomical units (AU)
- Mass: solar masses
- Time: years
- Gravitational constant: \(G=4\pi^2\)

Over the simulated 12-year interval, the relative energy error was approximately:

\[
3.38\times10^{-13}.
\]

This demonstrates the ability of the simulator to model a multi-body orbital system with good numerical accuracy.

## 7. Conclusion

The numerical experiments demonstrate that the simulator reproduces expected gravitational behaviour and that its numerical methods achieve accuracy consistent with their theoretical convergence orders.

The conservation tests and comparison with SciPy provide additional evidence supporting the reliability of the implementation.