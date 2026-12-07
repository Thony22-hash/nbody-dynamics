import numpy as np
import matplotlib.pyplot as plt


def plot_trajectories(positions_history, names=None, save_path=None):
    """Plot the trajectories of all bodies in a 2D simulation."""

    n_bodies = positions_history.shape[1]

    if positions_history.shape[2] != 2:
        raise ValueError("Trajectory plotting currently supports 2D systems.")

    for i in range(n_bodies):
        label = names[i] if names is not None else f"Body {i + 1}"

        plt.plot(
            positions_history[:, i, 0],
            positions_history[:, i, 1],
            label=label
        )

        plt.scatter(
            positions_history[0, i, 0],
            positions_history[0, i, 1],
            marker="o"
        )

    plt.xlabel("x position")
    plt.ylabel("y position")
    plt.title("N-Body Trajectories")
    plt.legend()
    plt.axis("equal")
    plt.grid()
    if save_path is not None:
        plt.savefig(save_path, dpi=300, bbox_inches="tight")

    plt.show()