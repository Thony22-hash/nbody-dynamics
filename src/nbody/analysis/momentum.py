import numpy as np


def linear_momentum(masses, velocities):
    """Calculate total linear momentum."""
    return np.sum(masses[:, np.newaxis] * velocities, axis=0)


def angular_momentum(masses, positions, velocities):
    """Calculate total angular momentum."""

    individual_momenta = masses[:, np.newaxis] * velocities

    if positions.shape[1] == 2:
        return np.sum(
            positions[:, 0] * individual_momenta[:, 1]
            - positions[:, 1] * individual_momenta[:, 0]
        )

    return np.sum(np.cross(positions, individual_momenta, axis=1), axis=0)