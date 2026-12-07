import numpy as np


def kinetic_energy(masses, velocities):
    """Calculate total kinetic energy."""
    return 0.5 * np.sum(
        masses[:, np.newaxis] * velocities**2
    )


def potential_energy(masses, positions, G=1.0):
    """Calculate total gravitational potential energy."""

    energy = 0.0
    n = len(masses)

    for i in range(n):
        for j in range(i + 1, n):
            distance = np.linalg.norm(positions[i] - positions[j])

            if distance == 0:
                raise ValueError("Two bodies cannot occupy the same position.")

            energy -= G * masses[i] * masses[j] / distance

    return energy


def total_energy(masses, positions, velocities, G=1.0):
    """Calculate total mechanical energy."""

    return (
        kinetic_energy(masses, velocities)
        + potential_energy(masses, positions, G)
    )