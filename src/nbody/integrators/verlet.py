from ..forces import calculate_accelerations


def verlet_step(masses, positions, velocities, dt, G=1.0):
    """Advance the system using velocity Verlet integration."""

    a_old = calculate_accelerations(masses, positions, G)

    new_positions = (
        positions + velocities * dt + 0.5 * a_old * dt**2
    )

    a_new = calculate_accelerations(masses, new_positions, G)

    new_velocities = velocities + 0.5 * (a_old + a_new) * dt

    return new_positions, new_velocities