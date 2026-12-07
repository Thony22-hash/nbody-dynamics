import numpy as np
from nbody.analysis.energy import total_energy


def test_total_energy():
    masses = np.array([1.0, 1.0])

    positions = np.array([
        [-0.5, 0.0],
        [0.5, 0.0]
    ])

    velocities = np.array([
        [0.0, -0.5],
        [0.0, 0.5]
    ])

    energy = total_energy(masses, positions, velocities)

    assert np.isclose(energy, -0.75)