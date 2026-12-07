
import numpy as np

from nbody.simulation import run_simulation
from nbody.analysis.energy import total_energy
from nbody.analysis.momentum import linear_momentum
from nbody.visualization.trajectories import plot_trajectories


# 1. Define the system
G = 1.0
masses = np.array([10.0, 1.0])

# Massive body at the origin; projectile approaches from the left
positions = np.array([
    [0.0, 0.0],
    [-10.0, 1.5]
])

velocities = np.array([
    [0.0, 0.0],
    [2.0, 0.0]
])


# 2. Simulation settings
dt = 0.001
steps = 30000

# 3. Initial diagnostics
initial_energy = total_energy(
    masses, positions, velocities, G
)

initial_momentum = linear_momentum(
    masses, velocities
)

initial_relative_velocity = velocities[1] - velocities[0]


# 4. Run simulation
pos, vel = run_simulation(
    masses, positions, velocities,
    dt, steps, G, method="rk4"
)


# 5. Final diagnostics
final_energy = total_energy(
    masses, pos[-1], vel[-1], G
)

final_momentum = linear_momentum(
    masses, vel[-1]
)

final_relative_velocity = vel[-1, 1] - vel[-1, 0]

scattering_angle = np.degrees(
    np.arctan2(
        final_relative_velocity[1],
        final_relative_velocity[0]
    )
)

print("Initial energy:", initial_energy)
print("Final energy:", final_energy)

print(
    "Relative energy error:",
    abs((final_energy - initial_energy) / initial_energy)
)

print("Initial momentum:", initial_momentum)
print("Final momentum:", final_momentum)

print("Initial relative velocity:", initial_relative_velocity)
print("Final relative velocity:", final_relative_velocity)
print("Scattering angle (degrees):", scattering_angle)


# 6. Plot trajectories
plot_trajectories(
    pos,
    names=["Massive body", "Projectile"]
)
