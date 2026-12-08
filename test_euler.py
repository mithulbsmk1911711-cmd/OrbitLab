from src.simulation.euler import euler_step

result = euler_step(
    position=(100, 50),
    velocity=(-5, -2),
    acceleration=(0, 0),
    dt=4
)
