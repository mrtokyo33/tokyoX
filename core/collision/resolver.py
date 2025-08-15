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
    a = contact.body_a
    b = contact.body_b
    
    e = min(a.restitution, b.restitution) if b else a.restitution
    sf = (a.static_friction + b.static_friction) * 0.5 if b else a.static_friction
    df = (a.dynamic_friction + b.dynamic_friction) * 0.5 if b else a.dynamic_friction
    
    relative_velocity = a.velocity if not b else a.velocity - b.velocity
    separating_velocity = (relative_velocity.x * contact.normal.x) + (relative_velocity.y * contact.normal.y)

    if separating_velocity > 0: return

    total_inverse_mass = a.inverse_mass + (b.inverse_mass if b else 0)
    if total_inverse_mass <= 0: return

    jn = -(1 + e) * separating_velocity / total_inverse_mass
    impulse_normal = contact.normal * jn

    a.velocity += impulse_normal * a.inverse_mass
    if b: b.velocity -= impulse_normal * b.inverse_mass

    tangent = relative_velocity - (contact.normal * separating_velocity)
    if tangent.magnitude() > 0.001:
        tangent = tangent.normalize()
        
        jt_sep = -((relative_velocity.x * tangent.x) + (relative_velocity.y * tangent.y)) / total_inverse_mass
        
        if abs(jt_sep) < jn * sf:
            friction_impulse = tangent * jt_sep
        else:
            friction_impulse = tangent * -jn * df

        a.velocity += friction_impulse * a.inverse_mass
        if b: b.velocity -= friction_impulse * b.inverse_mass