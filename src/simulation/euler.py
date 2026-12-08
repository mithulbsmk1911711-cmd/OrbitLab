


def euler_step(position, velocity, acceleration, dt):
   
   new_velocity = (
    velocity[0] + acceleration[0] * dt,
    velocity[1] + acceleration[1] * dt
)

   new_position = (
    position[0] + velocity[0] * dt,
    position[1] + velocity[1] * dt
)

   return new_position, new_velocity
result = euler_step(
    position=(100, 0),
    velocity=(10, 0),
    acceleration=(-2, 0),
    dt=3
)