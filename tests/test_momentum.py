import numpy as np
from nbody.analysis.momentum import linear_momentum, angular_momentum


def test_linear_momentum():
    masses = np.array([2.0, 3.0])

    velocities = np.array([
        [1.0, 0.0],
        [0.0, 2.0]
    ])

    expected = np.array([2.0, 6.0])

    assert np.allclose(linear_momentum(masses, velocities), expected)


def test_angular_momentum():
    masses = np.array([1.0])

    positions = np.array([[1.0, 0.0]])
    velocities = np.array([[0.0, 2.0]])

    expected = 2.0

    assert np.isclose(
        angular_momentum(masses, positions, velocities),
        expected
    )