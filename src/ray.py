from src.vector import Vector3D

class Ray:
    # Un rayo guarda desde dónde empieza y hacia dónde va.
    def __init__(self, origin, direction):
        self.origin = origin
        self.direction = direction

    def at(self, t):
        # Calcula un punto del rayo: origen + t por dirección.
        return self.origin + t * self.direction