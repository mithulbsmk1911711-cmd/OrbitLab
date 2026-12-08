from src.physics.body import Body

earth = Body(
    name="Earth",
    mass=5.97e24,
    position=(1.496e11, 0.0),
    velocity=(0.0, 29780.0)
)

print(earth)
print(earth.position)
print(earth.velocity)