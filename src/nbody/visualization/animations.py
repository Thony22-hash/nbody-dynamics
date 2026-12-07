
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter


def animate_trajectories(
    positions_history,
    save_path,
    names=None,
    frame_step=10
):
    """Create and save an animation of N-body trajectories."""

    n_bodies = positions_history.shape[1]

    fig, ax = plt.subplots(figsize=(7, 7))

    lines = []
    points = []

    for i in range(n_bodies):
        label = names[i] if names is not None else f"Body {i + 1}"

        line, = ax.plot([], [], label=label)
        point, = ax.plot([], [], "o")

        lines.append(line)
        points.append(point)

    margin = 0.1

    ax.set_xlim(
        np.min(positions_history[:, :, 0]) - margin,
        np.max(positions_history[:, :, 0]) + margin
    )

    ax.set_ylim(
        np.min(positions_history[:, :, 1]) - margin,
        np.max(positions_history[:, :, 1]) + margin
    )

    ax.set_xlabel("x position")
    ax.set_ylabel("y position")
    ax.set_title("Three-Body Figure-Eight Orbit")
    ax.set_aspect("equal")
    ax.grid()
    ax.legend()

    frame_indices = list(range(
        0, len(positions_history), frame_step
    ))

    if frame_indices[-1] != len(positions_history) - 1:
        frame_indices.append(len(positions_history) - 1)

    def update(frame):
        for i in range(n_bodies):
            x = positions_history[:frame + 1, i, 0]
            y = positions_history[:frame + 1, i, 1]

            lines[i].set_data(x, y)

            points[i].set_data(
                [positions_history[frame, i, 0]],
                [positions_history[frame, i, 1]]
            )

        return lines + points

    animation = FuncAnimation(
        fig,
        update,
        frames=frame_indices,
        interval=20,
        blit=True
    )

    animation.save(
        save_path,
        writer=PillowWriter(fps=30)
    )

    plt.close(fig)
