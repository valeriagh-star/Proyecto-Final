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

class Triangle:
    # Un triángulo está definido por tres vértices (v0, v1, v2) en sentido antihorario.
    def __init__(self, v0: Vector3D, v1: Vector3D, v2: Vector3D):
        self.v0 = v0
        self.v1 = v1
        self.v2 = v2
        # Precalculamos las aristas y la normal unitaria del plano del triángulo.
        self.edge1 = v1 - v0
        self.edge2 = v2 - v0
        self.normal = self.edge1.cross(self.edge2).normalize()

    def intersect(self, ray: Ray):
        # Algoritmo de Möller-Trumbore para intersección rayo-triángulo.
        epsilon = 1e-8
        h = ray.direction.cross(self.edge2)
        a = self.edge1.dot(h)

        # Si a es cercano a 0, el rayo es paralelo al plano del triángulo.
        if abs(a) < epsilon:
            return None

        f = 1.0 / a
        s = ray.origin - self.v0
        u = f * s.dot(h)

        # La coordenada baricéntrica u debe estar dentro de [0, 1].
        if u < 0.0 or u > 1.0:
            return None

        q = s.cross(self.edge1)
        v = f * ray.direction.dot(q)

        # La coordenada v y la suma u + v también deben permanecer dentro del triángulo.
        if v < 0.0 or (u + v) > 1.0:
            return None

        t = f * self.edge2.dot(q)
        if t <= epsilon:
            return None

        return t

    def normal_at(self, point: Vector3D) -> Vector3D:
        return self.normal

class Cube:
    # Caja alineada a los ejes (AABB) definida por su centro y tamaño (lado o dimensiones Vector3D).
    def __init__(self, center: Vector3D, size):
        self.center = center
        if isinstance(size, (int, float)):
            half = Vector3D(size / 2.0, size / 2.0, size / 2.0)
        else:
            half = Vector3D(size.x / 2.0, size.y / 2.0, size.z / 2.0)
        self.min_bound = center - half
        self.max_bound = center + half

    def intersect(self, ray: Ray):
        # Método de losas (Slab method) en los ejes X, Y y Z.
        t_min = -math.inf
        t_max = math.inf

        axes = [
            (ray.origin.x, ray.direction.x, self.min_bound.x, self.max_bound.x),
            (ray.origin.y, ray.direction.y, self.min_bound.y, self.max_bound.y),
            (ray.origin.z, ray.direction.z, self.min_bound.z, self.max_bound.z),
        ]

        for origin_c, dir_c, min_c, max_c in axes:
            if abs(dir_c) < 1e-8:
                # Rayo paralelo a este par de caras: si está fuera de la franja, no choca.
                if origin_c < min_c or origin_c > max_c:
                    return None
            else:
                t1 = (min_c - origin_c) / dir_c
                t2 = (max_c - origin_c) / dir_c
                if t1 > t2:
                    t1, t2 = t2, t1
                t_min = max(t_min, t1)
                t_max = min(t_max, t2)
                if t_min > t_max:
                    return None

        if t_min > 1e-8:
            return t_min
        if t_max > 1e-8:
            return t_max
        return None

    def normal_at(self, point: Vector3D) -> Vector3D:
        # Identificamos cuál de las 6 caras está más cerca del punto de impacto.
        epsilon = 1e-5
        if abs(point.x - self.min_bound.x) < epsilon:
            return Vector3D(-1.0, 0.0, 0.0)
        if abs(point.x - self.max_bound.x) < epsilon:
            return Vector3D(1.0, 0.0, 0.0)
        if abs(point.y - self.min_bound.y) < epsilon:
            return Vector3D(0.0, -1.0, 0.0)
        if abs(point.y - self.max_bound.y) < epsilon:
            return Vector3D(0.0, 1.0, 0.0)
        if abs(point.z - self.min_bound.z) < epsilon:
            return Vector3D(0.0, 0.0, -1.0)
        return Vector3D(0.0, 0.0, 1.0)

class Cylinder:
    # Cilindro finito con tapas, definido por su centro, radio, altura y eje (por defecto eje Y).
    def __init__(self, center: Vector3D, radius: float, height: float, axis: Vector3D = None):
        self.center = center
        self.radius = float(radius)
        self.height = float(height)
        self.axis = axis.normalize() if axis is not None else Vector3D(0.0, 1.0, 0.0)
        self.half_height = self.height / 2.0

    def intersect(self, ray: Ray):
        epsilon = 1e-8
        candidates = []

        # 1. Intersección con el cuerpo lateral infinito proyectando sobre el plano perpendicular al eje.
        oc = ray.origin - self.center
        d_perp = ray.direction.reject(self.axis)
        oc_perp = oc.reject(self.axis)

        a = d_perp.length_squared()
        b = 2.0 * oc_perp.dot(d_perp)
        c = oc_perp.length_squared() - self.radius * self.radius

        if a > epsilon:
            discriminant = b * b - 4.0 * a * c
            if discriminant >= 0.0:
                sqrt_disc = math.sqrt(discriminant)
                for t in ((-b - sqrt_disc) / (2.0 * a), (-b + sqrt_disc) / (2.0 * a)):
                    if t > epsilon:
                        hit_point = ray.origin + ray.direction * t
                        proj = (hit_point - self.center).dot(self.axis)
                        if -self.half_height <= proj <= self.half_height:
                            candidates.append(t)

        # 2. Intersección con las dos tapas circulares (superior e inferior).
        denom = ray.direction.dot(self.axis)
        if abs(denom) > epsilon:
            for sign in (-1.0, 1.0):
                cap_center = self.center + self.axis * (sign * self.half_height)
                t_cap = (cap_center - ray.origin).dot(self.axis) / denom
                if t_cap > epsilon:
                    hit_point = ray.origin + ray.direction * t_cap
                    radial = (hit_point - cap_center).reject(self.axis)
                    if radial.length_squared() <= self.radius * self.radius:
                        candidates.append(t_cap)

        return min(candidates) if candidates else None

    def normal_at(self, point: Vector3D) -> Vector3D:
        epsilon = 1e-5
        rel = point - self.center
        proj = rel.dot(self.axis)

        # Si el punto está sobre la tapa superior o inferior, la normal sigue el eje.
        if abs(proj - self.half_height) < epsilon:
            return self.axis
        if abs(proj + self.half_height) < epsilon:
            return -self.axis

        # En el cuerpo lateral, la normal apunta radialmente hacia afuera desde el eje.
        return rel.reject(self.axis).normalize() 