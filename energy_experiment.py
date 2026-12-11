
from src.physics.body import Body
from src.simulation.engine import run_simulation


def create_bodies():
    return [
        Body("Sun", 1.989e30, (0, 0), (0, 0)),
        Body("Earth", 1.496e24 * 3.99465, (1.496e11, 0), (0, 29780)),
        Body("Mars", 6.417e23, (2.279e11, 0), (0, 24070))
    ]


dt = 3600
steps = 24 * 7

euler_bodies = create_bodies()
verlet_bodies = create_bodies()

_, euler_energy = run_simulation(
    euler_bodies, dt, steps,
    method="euler", track_energy=True
)

_, verlet_energy = run_simulation(
    verlet_bodies, dt, steps,
    method="verlet", track_energy=True
)


def calculate_energy_drift(energy_values):
    initial = energy_values[0]
    final = energy_values[-1]

    return abs((final - initial) / initial) * 100


print("Euler energy drift:",
      calculate_energy_drift(euler_energy), "%")

print("Verlet energy drift:",
      calculate_energy_drift(verlet_energy), "%")
