import numpy as np
from .integrators.euler import euler_step
from .forces import calculate_accelerations
from .integrators.rk4 import rk4_step
from .integrators.verlet import verlet_step


def create_system(masses, positions, velocities):
    """Create and validate an N-body system."""

    masses = np.asarray(masses, dtype=float)
    positions = np.asarray(positions, dtype=float)
    velocities = np.asarray(velocities, dtype=float)

    if masses.ndim != 1:
        raise ValueError("Masses must be a 1D array.")

    if positions.shape != velocities.shape:
        raise ValueError("Positions and velocities must have the same shape.")

    if positions.ndim != 2 or positions.shape[0] != len(masses):
        raise ValueError("Each body must have a position and velocity.")

    if positions.shape[1] not in (2, 3):
        raise ValueError("Only 2D and 3D systems are supported.")

    if np.any(masses <= 0):
        raise ValueError("All masses must be positive.")

    return masses, positions, velocities



def run_simulation(masses, positions, velocities, dt, steps,
                   G=1.0, method="rk4"):

    if method == "euler":
        step_function = euler_step
    elif method == "rk4":
        step_function = rk4_step
    elif method == "verlet":
        step_function = verlet_step
    else:
        raise ValueError("Unknown integration method.")

    positions_history = [positions.copy()]
    velocities_history = [velocities.copy()]

    for _ in range(steps):
        positions, velocities = step_function(
            masses, positions, velocities, dt, G
        )

        positions_history.append(positions.copy())
        velocities_history.append(velocities.copy())

    return np.array(positions_history), np.array(velocities_history)