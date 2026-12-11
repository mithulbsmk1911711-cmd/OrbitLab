
from dataclasses import replace

from src.physics.energy import calculate_total_energy
from src.physics.collision import detect_collisions
from src.physics.gravity import total_gravitational_acceleration
from src.simulation.euler import euler_step
from src.simulation.verlet import velocity_verlet


def calculate_all_accelerations(bodies):
    accelerations = {}

    for body in bodies:
        total_acc = total_gravitational_acceleration(body, bodies)
        accelerations[body.name] = total_acc

    return accelerations


def update_bodies(bodies, accelerations, dt):
    for body in bodies:
        acceleration = accelerations[body.name]

        new_position, new_velocity = euler_step(
            body.position,
            body.velocity,
            acceleration,
            dt
        )

        body.position = new_position
        body.velocity = new_velocity


def update_bodies_verlet(bodies, accelerations, dt):
    predicted_bodies = []

    for body in bodies:
        acceleration = accelerations[body.name]

        new_position = (
            body.position[0] + body.velocity[0] * dt
            + 0.5 * acceleration[0] * dt**2,
            body.position[1] + body.velocity[1] * dt
            + 0.5 * acceleration[1] * dt**2
        )

        predicted_bodies.append(
            replace(body, position=new_position)
        )

    new_accelerations = calculate_all_accelerations(predicted_bodies)

    updates = []

    for body in bodies:
        new_position, new_velocity = velocity_verlet(
            body.position,
            body.velocity,
            accelerations[body.name],
            new_accelerations[body.name],
            dt
        )

        updates.append((body, new_position, new_velocity))

    for body, new_position, new_velocity in updates:
        body.position = new_position
        body.velocity = new_velocity


def run_simulation(
    bodies,
    dt,
    steps=24,
    method="euler",
    track_energy=False
):
    if method not in ("euler", "verlet"):
        raise ValueError("Method must be 'euler' or 'verlet'")

    history = {
        body.name: [] for body in bodies
    }

    energy_history = []

    if track_energy:
        energy_history.append(calculate_total_energy(bodies))

    for step in range(steps):
        # Check collisions before calculating gravity.
        collisions = detect_collisions(bodies)

        if collisions:
            print(f"Collision detected at step {step}: {collisions}")
            break

        accelerations = calculate_all_accelerations(bodies)

        if method == "euler":
            update_bodies(bodies, accelerations, dt)
        else:
            update_bodies_verlet(bodies, accelerations, dt)

        for body in bodies:
            history[body.name].append(body.position)

        if track_energy:
            energy_history.append(calculate_total_energy(bodies))

        # Check collisions again after movement.
        collisions = detect_collisions(bodies)

        if collisions:
            print(f"Collision detected at step {step + 1}: {collisions}")
            break

    if track_energy:
        return history, energy_history

    return history
