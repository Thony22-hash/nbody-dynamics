import numpy as np

from ..forces import calculate_accelerations


def euler_step(masses, positions, velocities, dt, G=1.0):
    """Advance an N-body system by one Euler timestep."""

    accelerations = calculate_accelerations(masses, positions, G)

    new_positions = positions + velocities * dt
    new_velocities = velocities + accelerations * dt

    return new_positions, new_velocities