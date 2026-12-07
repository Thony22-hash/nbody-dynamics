import numpy as np
from nbody.simulation import run_simulation
from nbody.analysis.energy import total_energy


def test_rk4_conserves_energy_better_than_euler():
    masses = np.array([1.0, 1.0])

    positions = np.array([
        [-0.5, 0.0],
        [0.5, 0.0]
    ])

    velocities = np.array([
        [0.0, -0.5],
        [0.0, 0.5]
    ])

    initial_energy = total_energy(masses, positions, velocities)

    euler_pos, euler_vel = run_simulation(
        masses, positions, velocities, 0.001, 1000,
        method="euler"
    )

    rk4_pos, rk4_vel = run_simulation(
        masses, positions, velocities, 0.001, 1000,
        method="rk4"
    )

    euler_error = abs(
        total_energy(masses, euler_pos[-1], euler_vel[-1])
        - initial_energy
    )

    rk4_error = abs(
        total_energy(masses, rk4_pos[-1], rk4_vel[-1])
        - initial_energy
    )

    assert rk4_error < euler_error
    
    
def test_verlet_energy_error():
    masses = np.array([1.0, 1.0])

    positions = np.array([
        [-0.5, 0.0],
        [0.5, 0.0]
    ])

    velocities = np.array([
        [0.0, -0.5],
        [0.0, 0.5]
    ])

    initial_energy = total_energy(masses, positions, velocities)

    errors = {}

    for method in ["euler", "rk4", "verlet"]:
        pos, vel = run_simulation(
            masses, positions, velocities,
            dt=0.001, steps=1000, method=method
        )

        final_energy = total_energy(masses, pos[-1], vel[-1])
        errors[method] = abs(final_energy - initial_energy)

    print("\nEnergy errors:", errors)

    assert errors["rk4"] < errors["euler"]
    assert errors["verlet"] < errors["euler"]