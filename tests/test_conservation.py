
import numpy as np
import pytest

from nbody.simulation import run_simulation
from nbody.analysis.momentum import linear_momentum
from nbody.analysis.energy import total_energy


@pytest.mark.parametrize("method", ["rk4", "verlet"])
def test_linear_momentum_conservation(method):

    masses = np.array([1.0, 2.0, 0.5])

    positions = np.array([
        [-1.0, 0.0],
        [1.0, 0.0],
        [0.0, 2.0]
    ])

    velocities = np.array([
        [0.0, -0.3],
        [0.0, 0.15],
        [0.6, 0.0]
    ])

    initial_momentum = linear_momentum(masses, velocities)

    pos, vel = run_simulation(
        masses,
        positions,
        velocities,
        dt=0.001,
        steps=1000,
        method=method
    )

    final_momentum = linear_momentum(masses, vel[-1])

    assert np.allclose(
        final_momentum,
        initial_momentum,
        atol=1e-10
    )


@pytest.mark.parametrize("method", ["rk4", "verlet"])
def test_energy_remains_bounded(method):

    masses = np.array([1.0, 1.0])

    positions = np.array([
        [-0.5, 0.0],
        [0.5, 0.0]
    ])

    speed = np.sqrt(0.5)

    velocities = np.array([
        [0.0, -speed],
        [0.0, speed]
    ])

    initial_energy = total_energy(
        masses, positions, velocities
    )

    pos, vel = run_simulation(
        masses,
        positions,
        velocities,
        dt=0.001,
        steps=5000,
        method=method
    )

    energy_errors = np.array([
        abs(
            (total_energy(masses, pos[i], vel[i]) - initial_energy)
            / initial_energy
        )
        for i in range(len(pos))
    ])

    assert np.max(energy_errors) < 1e-6
