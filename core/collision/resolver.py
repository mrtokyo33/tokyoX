from .contact import Contact
from ..math.vector import Vector2D

def resolve_collisions(contacts):
    for contact in contacts:
        resolve_penetration(contact)
        resolve_impulse(contact)

def resolve_penetration(contact: Contact):
    if contact.body_b:
        total_inverse_mass = contact.body_a.inverse_mass + contact.body_b.inverse_mass
        if total_inverse_mass == 0: return
        
        move_per_imass = contact.normal * (contact.depth / total_inverse_mass)
        contact.body_a.position += move_per_imass * contact.body_a.inverse_mass
        contact.body_b.position -= move_per_imass * contact.body_b.inverse_mass
    else:
        contact.body_a.position += contact.normal * contact.depth

def resolve_impulse(contact: Contact):
    e = contact.body_a.restitution if not contact.body_b else min(contact.body_a.restitution, contact.body_b.restitution)
    
    relative_velocity = contact.body_a.velocity if not contact.body_b else contact.body_a.velocity - contact.body_b.velocity
    separating_velocity = (relative_velocity.x * contact.normal.x) + (relative_velocity.y * contact.normal.y)

    if separating_velocity > 0: return

    total_inverse_mass = contact.body_a.inverse_mass + (contact.body_b.inverse_mass if contact.body_b else 0)
    if total_inverse_mass <= 0: return

    impulse_magnitude = -(1 + e) * separating_velocity / total_inverse_mass
    impulse_vector = contact.normal * impulse_magnitude

    contact.body_a.velocity += impulse_vector * contact.body_a.inverse_mass
    if contact.body_b:
        contact.body_b.velocity -= impulse_vector * contact.body_b.inverse_mass