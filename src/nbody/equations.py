
from .forces import calculate_accelerations


def equations_of_motion(masses, positions, velocities, G=1.0):
    """Return the time derivatives of positions and velocities."""

    accelerations = calculate_accelerations(
        masses, positions, G
    )

    return velocities, accelerations
