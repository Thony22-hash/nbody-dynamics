import csv
import numpy as np
import matplotlib.pyplot as plt

from nbody.simulation import run_simulation
from nbody.analysis.energy import total_energy


G = 1.0
masses = np.array([10.0, 1.0])

positions = np.array([
    [0.0, 0.0],
    [-10.0, 1.5]
])

velocities = np.array([
    [0.0, 0.0],
    [2.0, 0.0]
])

initial_energy = total_energy(
    masses, positions, velocities, G
)

# Different timestep sizes
timesteps = np.array([0.004, 0.002, 0.001, 0.0005])

errors = []

for dt in timesteps:

    steps = int(30.0 / dt)

    pos, vel = run_simulation(
        masses, positions, velocities,
        dt, steps, G, method="rk4"
    )

    final_energy = total_energy(
        masses, pos[-1], vel[-1], G
    )

    error = abs(
        (final_energy - initial_energy) / initial_energy
    )

    errors.append(error)

    print(f"dt = {dt:.5f}, relative energy error = {error:.6e}")


with open(
    "results/data/scattering_convergence.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.writer(file)

    writer.writerow(["timestep", "relative_energy_error"])

    writer.writerows(zip(timesteps, errors))
    
    

# Plot timestep dependence
plt.figure(figsize=(8, 5))

plt.loglog(timesteps, errors, "o-")

plt.xlabel("Timestep")
plt.ylabel("Relative energy error")
plt.title("Scattering: Timestep sensitivity")
plt.grid(True, which="both")

plt.savefig(
    "results/figures/scattering_convergence.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
