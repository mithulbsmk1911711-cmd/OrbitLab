
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

from src.physics.body import Body
from src.simulation.engine import run_simulation
import math


AU = 1.496e11  # One astronomical unit in metres



def validate_simulation_inputs(dt, steps, earth_mass, earth_velocity):
    if not isinstance(dt, (int, float)) or isinstance(dt, bool):
        raise TypeError("dt must be a number")

    if not math.isfinite(dt) or dt <= 0:
        raise ValueError("dt must be positive and finite")

    if not isinstance(steps, int) or isinstance(steps, bool):
        raise TypeError("steps must be an integer")

    if steps <= 0:
        raise ValueError("steps must be positive")

    if not isinstance(earth_mass, (int, float)) or isinstance(earth_mass, bool):
        raise TypeError("Earth mass must be numeric")

    if not math.isfinite(earth_mass) or earth_mass <= 0:
        raise ValueError("Earth mass must be positive and finite")

    if not isinstance(earth_velocity, tuple) or len(earth_velocity) != 2:
        raise ValueError("Earth velocity must be a 2D tuple")

    for value in earth_velocity:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError("Earth velocity values must be numeric")
        if not math.isfinite(value):
            raise ValueError("Earth velocity values must be finite")




def create_bodies(
    earth_mass=5.972e24,
    earth_position=(1.496e11, 0),
    earth_velocity=(0, 29780),
    mars_mass=6.417e23,
    mars_position=(2.279e11, 0),
    mars_velocity=(0, 24070)
):
    return [
        Body("Sun", 1.989e30, (0, 0), (0, 0), 6.957e8),
        Body("Earth", earth_mass, earth_position, earth_velocity, 6.371e6),
        Body("Mars", mars_mass, mars_position, mars_velocity, 3.390e6)
    ]

def animate_orbits(
    dt=3600,
    steps=24 * 356 * 2,
    method="verlet",
    earth_mass=5.972e24,
    earth_velocity=(0, 29780)
):
    validate_simulation_inputs(dt, steps, earth_mass, earth_velocity)
    

    bodies = create_bodies(
    earth_mass=earth_mass,
    earth_velocity=earth_velocity
)

    # Preserve initial positions before the engine changes the bodies.
    initial_positions = {
        body.name: body.position for body in bodies
    }

    # Run the actual Newtonian gravity simulation.
    history = run_simulation(
        bodies,
        dt,
        steps,
        method=method
    )

    # Include the initial position as the first animation frame.
    for name in history:
        history[name].insert(0, initial_positions[name])

    fig, ax = plt.subplots(figsize=(9, 9))
    ax.set_title("OrbitLab - Planetary Motion Simulator")
    ax.set_xlabel("Distance (AU)")
    ax.set_ylabel("Distance (AU)")
    ax.set_aspect("equal")

    ax.grid(True, alpha=0.3)

    colors = {
        "Sun": "orange",
        "Earth": "blue",
        "Mars": "red"
    }

    max_distance = max(
        abs(position[0] / AU)
        for positions in history.values()
        for position in positions
    )

    limit = max_distance * 1.2
    ax.set_xlim(-limit, limit)
    ax.set_ylim(-limit, limit)

    planets = {}
    trails = {}

    for name in history:
        planets[name], = ax.plot(
            [], [],
            "o",
            color=colors[name],
            markersize=10 if name == "Sun" else 6,
            label=name
        )

        trails[name], = ax.plot(
            [], [],
            "-",
            color=colors[name],
            alpha=0.5
        )

    ax.legend()

    def update(frame):
        for name, positions in history.items():
            x = [p[0] / AU for p in positions[:frame + 1]]
            y = [p[1] / AU for p in positions[:frame + 1]]

            planets[name].set_data([x[-1]], [y[-1]])
            trails[name].set_data(x, y)

        return list(planets.values()) + list(trails.values())

    animation = FuncAnimation(
        fig,
        update,
        frames=len(history["Earth"]),
        interval=30,
        blit=True
    )

    plt.show()



if __name__ == "__main__":
    animate_orbits(
        earth_mass=5.972e24 * 2,
        earth_velocity=(0, 29780)
    )
