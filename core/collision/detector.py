import math
from collections import defaultdict
from ..math.vector import Vector2D
from .contact import Contact

class SpatialGrid:
    def __init__(self, bounds, cell_size):
        self.bounds = bounds
        self.cell_size = cell_size
        self.grid = defaultdict(list)

    def clear(self):
        self.grid.clear()

    def get_cell_coords(self, position):
        return (int(position.x // self.cell_size), int(position.y // self.cell_size))

    def insert(self, body):
        self.grid[self.get_cell_coords(body.position)].append(body)

    def get_potential_contacts(self, body):
        potential_contacts = []
        coords = self.get_cell_coords(body.position)
        
        for dy in range(-1, 2):
            for dx in range(-1, 2):
                cell_key = (coords[0] + dx, coords[1] + dy)
                if cell_key in self.grid:
                    potential_contacts.extend(self.grid[cell_key])
        return potential_contacts

def detect_collisions(bodies, bounds):
    contacts = []
    cell_size = 50.0 
    grid = SpatialGrid(bounds, cell_size)

    for body in bodies:
        grid.insert(body)

    for p1 in bodies:
        potential_partners = grid.get_potential_contacts(p1)
        for p2 in potential_partners:
            if p1 is p2: continue
            
            # Evita checagens duplicadas (p1,p2) e (p2,p1)
            if id(p1) > id(p2): continue

            dist_vec = p1.position - p2.position
            dist_sq = dist_vec.x**2 + dist_vec.y**2
            min_dist = p1.radius + p2.radius

            if dist_sq > 0 and dist_sq < min_dist**2:
                dist = math.sqrt(dist_sq)
                normal = dist_vec / dist
                depth = min_dist - dist
                contacts.append(Contact(p1, p2, normal, depth))

    for p in bodies:
        if p.position.x - p.radius < bounds.left():
            contacts.append(Contact(p, None, Vector2D(1, 0), p.radius - p.position.x + bounds.left()))
        if p.position.x + p.radius > bounds.right():
            contacts.append(Contact(p, None, Vector2D(-1, 0), p.radius + p.position.x - bounds.right()))
        if p.position.y - p.radius < bounds.top():
            contacts.append(Contact(p, None, Vector2D(0, 1), p.radius - p.position.y + bounds.top()))
        if p.position.y + p.radius > bounds.bottom():
            contacts.append(Contact(p, None, Vector2D(0, -1), p.radius + p.position.y - bounds.bottom()))
            
    return contacts