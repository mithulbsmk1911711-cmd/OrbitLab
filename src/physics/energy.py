
import math

from src.physics.gravity import G


def calculate_kinetic_energy(bodies):
    total = 0.0

    for body in bodies:
        speed_squared = (
            body.velocity[0] ** 2
            + body.velocity[1] ** 2
        )

        total += 0.5 * body.mass * speed_squared

    return total


def calculate_potential_energy(bodies):
    total = 0.0

    for i in range(len(bodies)):
        for j in range(i + 1, len(bodies)):
            body_a = bodies[i]
            body_b = bodies[j]

            dx = body_b.position[0] - body_a.position[0]
            dy = body_b.position[1] - body_a.position[1]

            distance = math.hypot(dx, dy)

            if distance == 0:
                raise ValueError("Two bodies cannot occupy the same position")

            total -= G * body_a.mass * body_b.mass / distance

    return total


def calculate_total_energy(bodies):
    kinetic = calculate_kinetic_energy(bodies)
    potential = calculate_potential_energy(bodies)

    return kinetic + potential
