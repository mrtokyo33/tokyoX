from core.math.vector import Vector2D
from core.rigidBody import RigidBody

class GravityForce:
    def __init__(self, gravity: Vector2D):
        self.gravity = gravity

    def generate(self, body: RigidBody):
        if body.inverse_mass <= 0: return
        body.add_force(self.gravity * body.mass)

class DragForce:
    def __init__(self, k1, k2):
        self.k1 = k1
        self.k2 = k2
    
    def generate(self, body: RigidBody):
        velocity_mag = body.velocity.magnitude()
        if velocity_mag <= 0: return
        
        drag_mag = (self.k1 * velocity_mag) + (self.k2 * velocity_mag * velocity_mag)
        drag_force = body.velocity.normalize() * -drag_mag
        body.add_force(drag_force)