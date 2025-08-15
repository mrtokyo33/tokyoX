from PyQt6.QtCore import QRectF
from .rigidBody import RigidBody
from .collision import detector, resolver

class PhysicsWorld:
    def __init__(self):
        self.bodies = []
        self.force_registry = {}
        self.bounds = QRectF()

    def add_body(self, body: RigidBody):
        if body not in self.bodies:
            self.bodies.append(body)

    def add_force_generator(self, body: RigidBody, generator):
        if body not in self.force_registry:
            self.force_registry[body] = []
        self.force_registry[body].append(generator)

    def clear(self):
        self.bodies.clear()
        self.force_registry.clear()

    def update(self, dt: float):
        for body, generators in self.force_registry.items():
            for gen in generators:
                gen.generate(body)

        for body in self.bodies:
            body.integrate(dt)

        contacts = detector.detect_collisions(self.bodies, self.bounds)
        resolver.resolve_collisions(contacts)
        return contacts