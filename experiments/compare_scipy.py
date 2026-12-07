
import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp

from nbody.simulation import run_simulation


# Initial conditions
G = 1.0
masses = np.array([1.0, 1.0])

positions = np.array([
    [-0.5, 0.0],
    [ 0.5, 0.0]
])

speed = np.sqrt(0.5)

velocities = np.array([
    [0.0, -speed],
    [0.0, speed]
])

# Simulation settings
period = 2 * np.pi / np.sqrt(2)
dt = 0.01
steps = 1000

time = np.arange(steps + 1) * dt


# Our RK4 simulation
rk4_pos, rk4_vel = run_simulation(
    masses, positions, velocities,
    dt, steps, G, "rk4"
)


# Define the equations for SciPy
def derivatives(t, state):

    r = state[:4].reshape(2, 2)
    v = state[4:].reshape(2, 2)

    acceleration = np.zeros_like(r)

    for i in range(2):
        for j in range(2):
            if i != j:
                displacement = r[j] - r[i]
                distance = np.linalg.norm(displacement)

                acceleration[i] += (
                    G * masses[j] * displacement / distance**3
                )

    return np.concatenate([v.flatten(), acceleration.flatten()])


# Initial state
initial_state = np.concatenate([
    positions.flatten(),
    velocities.flatten()
])

# SciPy reference solution
solution = solve_ivp(
    derivatives,
    (0, steps * dt),
    initial_state,
    t_eval=time,
    rtol=1e-12,
    atol=1e-14
)

scipy_pos = solution.y[:4].T.reshape(-1, 2, 2)

# Compare the results
differences = np.linalg.norm(
    rk4_pos - scipy_pos,
    axis=(1, 2)
)

print("Maximum position difference:", np.max(differences))

# Plot the difference
plt.figure(figsize=(9, 5))
plt.semilogy(time, differences)

plt.xlabel("Time")
plt.ylabel("Position difference")
plt.title("Our RK4 vs SciPy solve_ivp")
plt.grid()
plt.show()
