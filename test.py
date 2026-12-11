from src.physics.body import Body
from src.simulation.exporter import save_to_csv
from src.simulation.engine import run_simulation

from src.simulation.engine import (
    calculate_all_accelerations,
    update_bodies
)

# Create celestial bodies
sun = Body("Sun", 1.989e30, (0, 0), (0, 0))
earth = Body("Earth", 5.972e24, (1.496e11, 0), (0, 29780))
mars = Body("Mars", 6.417e23, (2.279e11, 0), (0, 24070))

bodies = [sun, earth, mars]
dt = 3600
steps = 24 * 7

history = run_simulation(bodies, dt, steps)
print("Earth positions:")
for position in history["Earth"]:
    print(position)
print("Total recorded:", len(history["Earth"]))



for body_name, positions in history.items():
    print(f"\n{body_name}:")
    print("Recorded positions:", len(positions))
    print("Initial:", positions[0])
    print("Final:", positions[-1])
save_to_csv(history, "results/orbit_results.csv")

print("CSV exported successfully!")

# Create fresh bodies for Euler
euler_bodies = [
    Body("Sun", 1.989e30, (0, 0), (0, 0)),
    Body("Earth", 5.972e24, (1.496e11, 0), (0, 29780)),
    Body("Mars", 6.417e23, (2.279e11, 0), (0, 24070))
]

# Create fresh bodies for Verlet
verlet_bodies = [
    Body("Sun", 1.989e30, (0, 0), (0, 0)),
    Body("Earth", 5.972e24, (1.496e11, 0), (0, 29780)),
    Body("Mars", 6.417e23, (2.279e11, 0), (0, 24070))
]

euler_history = run_simulation(
    euler_bodies, 3600, 168, method="euler"
)

verlet_history = run_simulation(
    verlet_bodies, 3600, 168, method="verlet"
)

print("Euler Earth final position:", euler_history["Earth"][-1])
print("Verlet Earth final position:", verlet_history["Earth"][-1])

