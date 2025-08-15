from .math.vector import Vector2D

class RigidBody:
    def __init__(self, position: Vector2D, radius: float, mass: float = 1.0):
        self.position = position
        self.velocity = Vector2D()
        self.force_accumulator = Vector2D()
        
        self.radius = radius
        self.mass = mass if mass > 0 else 1.0
        self.inverse_mass = 1.0 / self.mass if mass > 0 else 0.0
        
        self.restitution = 0.7
        self.static_friction = 0.6
        self.dynamic_friction = 0.4

    def add_force(self, force: Vector2D):
        self.force_accumulator += force

    def clear_forces(self):
        self.force_accumulator = Vector2D()

    def get_momentum(self):
        return self.velocity * self.mass
    
    def get_kinetic_energy(self):
        return 0.5 * self.mass * (self.velocity.x**2 + self.velocity.y**2)
    
    def integrate(self, dt: float):
        if self.inverse_mass <= 0: return

        acceleration = self.force_accumulator * self.inverse_mass
        self.velocity += acceleration * dt
        self.position += self.velocity * dt
        self.clear_forces()