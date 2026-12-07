
import numpy as np
import matplotlib.pyplot as plt
import csv

from nbody.simulation import run_simulation


# Initial circular binary system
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

# Analytical orbital period
period = 2 * np.pi / np.sqrt(2)

# Number of steps per orbit
step_counts = np.array([20, 40, 80, 160, 320])

errors = {
    "rk4": [],
    "verlet": []
}

# Integrate for exactly one orbital period
for n_steps in step_counts:

    dt = period / n_steps

    for method in ["rk4", "verlet"]:

        pos, vel = run_simulation(
            masses,
            positions,
            velocities,
            dt,
            n_steps,
            G,
            method
        )

        # After one exact orbital period, the system
        # should return to its initial state.
        position_error = np.linalg.norm(pos[-1] - positions)
        velocity_error = np.linalg.norm(vel[-1] - velocities)

        total_error = np.sqrt(
            position_error**2 + velocity_error**2
        )

        errors[method].append(total_error)


# Estimate convergence orders
for method in ["rk4", "verlet"]:

    slope = np.polyfit(
        np.log(1 / step_counts),
        np.log(errors[method]),
        1
    )[0]

    print(f"{method.upper()} estimated order: {slope:.3f}")


# Save convergence results to CSV
with open(
    "results/data/integrator_convergence.csv",
    "w",
    newline="",
    encoding="utf-8"
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "steps_per_orbit",
        "timestep",
        "rk4_error",
        "verlet_error"
    ])

    for i, n_steps in enumerate(step_counts):

        writer.writerow([
            n_steps,
            period / n_steps,
            errors["rk4"][i],
            errors["verlet"][i]
        ])
        


# Plot convergence
plt.figure(figsize=(8, 5))

plt.loglog(
    1 / step_counts,
    errors["rk4"],
    "o-",
    label="RK4"
)

plt.loglog(
    1 / step_counts,
    errors["verlet"],
    "o-",
    label="Velocity Verlet"
)

plt.xlabel("Timestep")
plt.ylabel("Final state error")
plt.title("Integrator convergence")
plt.legend()
plt.grid(True, which="both")

plt.savefig(
    "results/figures/integrator_convergence.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
