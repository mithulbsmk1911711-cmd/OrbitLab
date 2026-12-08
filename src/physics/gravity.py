
from .vectors import subtract, magnitude, scale, add

G = 6.67430e-11

def gravitational_acceleration(target, source):

    direction = subtract(source.position, target.position)


    distance = magnitude(direction)
    if distance == 0:
         
         raise ValueError("Two bodies cannot occupy the same position")

    unit_direction = scale(direction, 1 / distance)



    acceleration_strength = G * source.mass / (distance ** 2)
    acceleration = scale(unit_direction,acceleration_strength)
    return acceleration


def total_gravitational_acceleration(target, bodies):
    total = (0, 0)

    for source in bodies:

        if source == target:
            continue

        gravity_source = gravitational_acceleration(target,source)
        
        

        total = add(total,gravity_source)

    return total


