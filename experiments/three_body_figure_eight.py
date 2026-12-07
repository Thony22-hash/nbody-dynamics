
import numpy as np
import matplotlib.pyplot as plt

from nbody.simulation import run_simulation
from nbody.analysis.energy import total_energy
from nbody.analysis.momentum import linear_momentum
from nbody.visualization.trajectories import plot_trajectories
from nbody.visualization.animations import animate_trajectories


# 1. System parameters
G = 1.0
masses = np.array([1.0, 1.0, 1.0])

# 2. Initial positions
positions = np.array([
    [-0.97000436,  0.24308753],
    [ 0.97000436, -0.24308753],
    [ 0.0,         0.0]
])

# 3. Initial velocities
velocities = np.array([
    [ 0.466203685,  0.43236573],
    [ 0.466203685,  0.43236573],
    [-0.93240737,  -0.86473146]
])

# 4. Simulation parameters
dt = 0.001
period = 6.3259
steps = int(period / dt)

# 5. Initial diagnostics
initial_energy = total_energy(
    masses, positions, velocities, G
)

initial_momentum = linear_momentum(
    masses, velocities
)

# 6. Run the simulation
pos, vel = run_simulation(
    masses, positions, velocities,
    dt, steps, G, method="rk4"
)

# 7. Final diagnostics
final_energy = total_energy(
    masses, pos[-1], vel[-1], G
)

final_momentum = linear_momentum(
    masses, vel[-1]
)

print("Initial energy:", initial_energy)
print("Final energy:", final_energy)

print(
    "Relative energy error:",
    abs((final_energy - initial_energy) / initial_energy)
)

print("Initial momentum:", initial_momentum)
print("Final momentum:", final_momentum)

# 8. Plot trajectories
plot_trajectories(
    pos,
    names=["Body 1", "Body 2", "Body 3"],
    save_path="results/figures/figure_eight.png"
)

animate_trajectories(
    pos,
    save_path="results/animations/figure_eight.gif",
    names=["Body 1", "Body 2", "Body 3"],
    frame_step=10
)
