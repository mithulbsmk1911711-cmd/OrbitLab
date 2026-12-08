from dataclasses import dataclass


@dataclass
class Body:
    name: str
    mass: float
    position: tuple[float, float]
    velocity: tuple[float, float]