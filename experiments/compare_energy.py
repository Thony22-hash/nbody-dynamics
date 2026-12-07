
import numpy as np
import matplotlib.pyplot as plt

from nbody.simulation import run_simulation
from nbody.analysis.energy import total_energy


# 1. Define a circular two-body orbit
G = 1.0
masses = np.array([1.0, 1.0])

positions = np.array([
    [-0.5, 0.0],
    [ 0.5, 0.0]
])

speed = np.sqrt(0.5)

velocities = np.array([
    [0.0, -speed],
    [0.0,  speed]
])


# 2. Set the simulation duration
dt = 0.01

period = 2 * np.pi / np.sqrt(2)
number_of_periods = 20

steps = int(number_of_periods * period / dt)
time = np.arange(steps + 1) * dt


# 3. Calculate the initial energy
initial_energy = total_energy(
    masses, positions, velocities, G
)


# 4. Run both integrators
results = {}

for method in ["rk4", "verlet"]:

    pos, vel = run_simulation(
        masses, positions, velocities,
        dt, steps, G, method
    )

    energy = np.array([
        total_energy(masses, pos[i], vel[i], G)
        for i in range(len(time))
    ])

    relative_error = (energy - initial_energy) / abs(initial_energy)

    results[method] = relative_error

    print(
        f"{method.upper()} maximum relative energy error:",
        np.max(np.abs(relative_error))
    )


# 5. Plot the energy errors
plt.figure(figsize=(10, 5))

plt.plot(time, results["rk4"], label="RK4")
plt.plot(time, results["verlet"], label="Velocity Verlet")

plt.xlabel("Time")
plt.ylabel("Relative energy error")
plt.title("Long-term energy conservation")
plt.legend()
plt.grid()

plt.savefig(
    "results/figures/energy_conservation.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
