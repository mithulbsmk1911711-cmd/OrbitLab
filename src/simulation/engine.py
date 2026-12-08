from src.physics.gravity import total_gravitational_acceleration
from src.simulation.euler import euler_step
def calculate_all_accelerations(bodies):
    accelerations = {}

    for body in bodies:
        tot_acc = total_gravitational_acceleration(body,bodies)

        accelerations[body.name] = tot_acc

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
def run_simulation(bodies, dt, steps = 24):
    history = {}

    for body in bodies:
        history[body.name] = []
    for step in range(steps):
        accelerations = calculate_all_accelerations(bodies)
        update_bodies(bodies, accelerations, dt)

        for body in bodies:
            history[body.name].append(body.position)
    return history