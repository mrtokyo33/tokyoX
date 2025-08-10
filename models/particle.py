from core.math.vector import Vector2D
from core.rigidBody import RigidBody

class ParticleModel:
    def __init__(self, position: Vector2D, radius: float = 10.0, mass: float = 1.0, color: str = "#9b59b6"):
        self.body = RigidBody(position=position, radius=radius, mass=mass)
        self.color = color