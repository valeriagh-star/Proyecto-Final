import math
from src.vector import Vector3D
from src.ray import Ray

class Sphere:
    #Matemáticmanete, una esfera está definida por su centro y radio.
    def __init__(self, center, radius):
        self.center = center
        self.radius = radius

    def intersect(self, ray):
        #Vector del centro de la esfera al origen del rayo.
        oc = ray.origin - self.center

        # Coeficientes de la ecuación cuadrática que da los puntos donde el rayo puede cruzar la esfera.
        a = ray.direction.dot(ray.direction)
        b = 2.0 * oc.dot(ray.direction)
        c = oc.dot(oc) - self.radius * self.radius

        # El discriminante indica si el rayo toca la esfera, si es negativo, no hay intersección real.
        discriminant = b * b - 4.0 * a * c

        if discriminant < 0:
            return None

        # Las dos soluciones representan los posibles cruces del rayo con la superficie.
        sqrt_discriminant = math.sqrt(discriminant)
        t1 = (-b - sqrt_discriminant) / (2.0 * a)
        t2 = (-b + sqrt_discriminant) / (2.0 * a)

        # Conservamos solo los cruces que están delante del origen.
        positive_roots = [t for t in (t1, t2) if t > 0]

        if not positive_roots:
            return None

        # Devolver el t menor significa elegir el impacto más cercano.
        return min(positive_roots)

    def normal_at(self, point):
        # La normal va desde el centro hasta el punto de la superficie, normalizamos para que su longitud sea 1.
        return (point - self.center).normalize()

class Plane:
    # Un plano se define con un punto que pertenece a él y un vector perpendicular llamado normal.
    def __init__(self, point, normal):
        self.point = point
        self.normal = normal.normalize() # Guardamos la normal con longitud 1.

    def intersect(self, ray: Ray):
        denominator = ray.direction.dot(self.normal)

        if abs(denominator) < 1e-8: #Comprueba si el denominador es cero o tan pequeño que es mejor tomarlo como cero.
            return None #el rayo es paralelo o casi paralelo al plano.

        t = (self.point - ray.origin).dot(self.normal) / denominator # Cuanto avanza el rayo para llegar al plano.

        if t <= 0: #Descarta el cruce si queda en el origen o detrás de él.
            return None

        return t

    def normal_at(self, point: Vector3D):
        # La normal de un plano es igual en todos sus puntos.
        return self.normal