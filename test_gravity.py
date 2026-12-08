
from src.physics.body import Body
from src.physics.gravity import gravitational_acceleration

sun = Body(
    name="Sun",
    mass=1.989e30,
    position=(0.0, 0.0),
    velocity=(0.0, 0.0)
)

earth = Body(
    name="Earth",
    mass=5.972e24,
    position=(1.496e11, 0.0),
    velocity=(0.0, 29780.0)
)

mars = Body(
    name="Mars",
    mass=6.417e23,
    position=(2.279e11, 0.0),
    velocity=(0.0, 24070.0)
)
same_position = Body(
    name="Test Planet",
    mass=1e24,
    position=(0.0, 0.0),
    velocity=(0.0, 0.0)
)

try:
    gravitational_acceleration(same_position, sun)
except ValueError as error:
    print("Error handled:", error)

print("Earth acceleration:", gravitational_acceleration(earth, sun))
print("Mars acceleration:", gravitational_acceleration(mars, sun))
same_position = Body(
    name="Test Planet",
    mass=1e24,
    position=(0.0, 0.0),
    velocity=(0.0, 0.0)
)




position = (100, 0)
velocity = (10, 0)
acceleration = (-2, 0)
dt = 3

new_velocity = (
    velocity[0] + acceleration[0] * dt,
    velocity[1] + acceleration[1] * dt
)

new_position = (
    position[0] + velocity[0] * dt,
    position[1] + velocity[1] * dt
)

print("New velocity:", new_velocity)
print("New position:", new_position)
