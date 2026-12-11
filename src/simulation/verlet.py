
import math


def validate_vector(vector, name):
    if not isinstance(vector, tuple):
        raise TypeError(f"{name} must be a tuple")

    if len(vector) != 2:
        raise ValueError(f"{name} must contain exactly 2 elements")

    for value in vector:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise TypeError(f"{name} must contain only numeric values")

        if not math.isfinite(value):
            raise ValueError(f"{name} must contain finite values")


def velocity_verlet(
    position: tuple[float, float],
    velocity: tuple[float, float],
    acceleration: tuple[float, float],
    new_acceleration: tuple[float, float],
    dt: float
) -> tuple[tuple[float, float], tuple[float, float]]:

    # Validate time step
    if isinstance(dt, bool) or not isinstance(dt, (int, float)):
        raise TypeError("dt must be a number")

    if not math.isfinite(dt) or dt <= 0:
        raise ValueError("dt must be positive and finite")

    # Validate vectors
    validate_vector(position, "position")
    validate_vector(velocity, "velocity")
    validate_vector(acceleration, "acceleration")
    validate_vector(new_acceleration, "new_acceleration")

    # Update position
    new_position = (
        position[0] + velocity[0] * dt + 0.5 * acceleration[0] * dt**2,
        position[1] + velocity[1] * dt + 0.5 * acceleration[1] * dt**2
    )

    # Update velocity
    new_velocity = (
        velocity[0] + 0.5 * (acceleration[0] + new_acceleration[0]) * dt,
        velocity[1] + 0.5 * (acceleration[1] + new_acceleration[1]) * dt
    )

    return new_position, new_velocity
