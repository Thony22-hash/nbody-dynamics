from ..forces import calculate_accelerations


def rk4_step(masses, positions, velocities, dt, G=1.0):
    """Advance an N-body system by one RK4 timestep."""

    # First evaluation
    k1_r = velocities
    k1_v = calculate_accelerations(masses, positions, G)

    # Second evaluation
    k2_r = velocities + 0.5 * dt * k1_v
    k2_v = calculate_accelerations(
        masses, positions + 0.5 * dt * k1_r, G
    )

    # Third evaluation
    k3_r = velocities + 0.5 * dt * k2_v
    k3_v = calculate_accelerations(
        masses, positions + 0.5 * dt * k2_r, G
    )

    # Fourth evaluation
    k4_r = velocities + dt * k3_v
    k4_v = calculate_accelerations(
        masses, positions + dt * k3_r, G
    )

    # Update positions and velocities
    new_positions = positions + (dt / 6) * (
        k1_r + 2*k2_r + 2*k3_r + k4_r
    )

    new_velocities = velocities + (dt / 6) * (
        k1_v + 2*k2_v + 2*k3_v + k4_v
    )

    return new_positions, new_velocities