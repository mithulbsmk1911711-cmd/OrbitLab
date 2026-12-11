
import math


def detect_collisions(bodies):
    collisions = []

    for i in range(len(bodies)):
        for j in range(i + 1, len(bodies)):
            body_a = bodies[i]
            body_b = bodies[j]

            dx = body_b.position[0] - body_a.position[0]
            dy = body_b.position[1] - body_a.position[1]

            distance = math.hypot(dx, dy)
            minimum_distance = body_a.radius + body_b.radius

            if distance <= minimum_distance:
                collisions.append((body_a.name, body_b.name))

    return collisions
