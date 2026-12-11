
from src.physics.body import Body
from src.physics.collision import detect_collisions

earth = Body("Earth", 5.972e24, (0, 0), (0, 0), 10)
mars = Body("Mars", 6.417e23, (20, 0), (0, 0), 5)
bodies = [earth, mars]

result = detect_collisions(bodies)

print("Collisions:", result)
