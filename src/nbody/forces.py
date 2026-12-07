import numpy as np


def calculate_accelerations(masses, positions, G=1.0):
    """Calculate gravitational acceleration on every body."""

    n = len(masses)
    accelerations = np.zeros_like(positions, dtype=float)

    for i in range(n):
        for j in range(n):
            if i == j:
                continue

            displacement = positions[j] - positions[i]
            distance = np.linalg.norm(displacement)

            if distance == 0:
                raise ValueError("Two bodies cannot occupy the same position.")

            accelerations[i] += (
                G * masses[j] * displacement / distance**3
            )

    return accelerations