
import numpy as np

from nbody.simulation import run_simulation
from nbody.analysis.energy import total_energy
from nbody.analysis.momentum import linear_momentum
from nbody.visualization.trajectories import plot_trajectories
from nbody.visualization.animations import animate_trajectories


# 1. Units: AU, solar masses, years
G = 4 * np.pi**2

names = ["Sun", "Earth", "Jupiter"]

masses = np.array([
    1.0,
    3.003e-6,
    9.545e-4
])


# 2. Approximate initial positions (AU)
positions = np.array([
    [0.0, 0.0],
    [1.0, 0.0],
    [0.0, 5.2]
])


# 3. Approximate circular orbital velocities (AU/year)
earth_speed = np.sqrt(G / 1.0)
jupiter_speed = np.sqrt(G / 5.2)

velocities = np.array([
    [0.0, 0.0],
    [0.0, earth_speed],
    [-jupiter_speed, 0.0]
])


# 4. Shift to the centre-of-mass frame
total_mass = np.sum(masses)

com_position = np.sum(
    masses[:, None] * positions, axis=0
) / total_mass

com_velocity = np.sum(
    masses[:, None] * velocities, axis=0
) / total_mass

positions -= com_position
velocities -= com_velocity


# 5. Simulation settings
dt = 0.001
years = 12
steps = int(years / dt)


# 6. Initial diagnostics
initial_energy = total_energy(
    masses, positions, velocities, G
)

initial_momentum = linear_momentum(
    masses, velocities
)


# 7. Run simulation
pos, vel = run_simulation(
    masses, positions, velocities,
    dt, steps, G, method="rk4"
)


# 8. Final diagnostics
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


# 9. Plot trajectories
plot_trajectories(pos, names)

animate_trajectories(
    pos,
    save_path="results/animations/solar_system.gif",
    names=["Sun", "Earth", "Jupiter"],
    frame_step=40
)
