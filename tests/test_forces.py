import numpy as np
from nbody.forces import calculate_accelerations


def test_two_body_acceleration():
    masses = np.array([1.0, 2.0])

    positions = np.array([
        [0.0, 0.0],
        [1.0, 0.0]
    ])

    accelerations = calculate_accelerations(
        masses, positions, G=1.0
    )

    expected = np.array([
        [2.0, 0.0],
        [-1.0, 0.0]
    ])

    assert np.allclose(accelerations, expected)