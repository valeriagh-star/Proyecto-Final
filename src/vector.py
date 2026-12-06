# Clase para representar un vector 3D

import math

class Vector3D:
    def __init__(self, x=0.0, y=0.0, z=0.0):
        self.x = float(x)
        self.y = float(y)
        self.z = float(z)

    # Representación legible del vector
    def __repr__(self):
        return f"Vector3D({self.x}, {self.y}, {self.z})"

    # Permite comparar Vector3D(1,0,0) == Vector3D(1,0,0) en pytest
    def __eq__(self, other):
        if not isinstance(other, Vector3D):
            return False
        return (math.isclose(self.x, other.x, abs_tol=1e-6) and
                math.isclose(self.y, other.y, abs_tol=1e-6) and
                math.isclose(self.z, other.z, abs_tol=1e-6))

    # Suma de dos vectores
    def __add__(self, other):
        return Vector3D(self.x + other.x, self.y + other.y, self.z + other.z)

    # Resta de dos vectores
    def __sub__(self, other):
        return Vector3D(self.x - other.x, self.y - other.y, self.z - other.z)

    # Multiplicación de un vector por un escalar
    def __mul__(self, scalar):
        if isinstance(scalar, (int, float)):
            return Vector3D(self.x * scalar, self.y * scalar, self.z * scalar)
        return Vector3D(self.x * scalar.x, self.y * scalar.y, self.z * scalar.z)

    # Permite la multiplicación escalar desde el lado izquierdo
    def __rmul__(self, scalar):
        return self.__mul__(scalar)

    # División de un vector por un escalar y división de un vector por otro vector componente a componente
    def __truediv__(self, scalar):
        if isinstance(scalar, (int, float)):
            return Vector3D(self.x / scalar, self.y / scalar, self.z / scalar)
        return Vector3D(self.x / scalar.x, self.y / scalar.y, self.z / scalar.z)

    # Producto punto (en iluminación: N es el vector normal de la superficie y L el vector hacia la luz)
    def dot(self, other) -> float:
        """Producto punto N · L (donde N es la normal y L la dirección de la luz)"""
        return self.x * other.x + self.y * other.y + self.z * other.z

    # Norma y normalización de vectores
    def norm(self) -> float:
        """Calcula la magnitud o norma del vector."""
        return math.sqrt(self.dot(self))

    def normalize(self):
        """Devuelve el vector unitario (longitud 1)."""
        n = self.norm()
        if n == 0:
            return Vector3D(0.0, 0.0, 0.0)
        return self / n

    # Limitar los valores de color al rango [0.0, 1.0]
    def clamp(self, min_val=0.0, max_val=1.0):
        """Limita cada componente al rango [0.0, 1.0]."""
        return Vector3D(
            max(min_val, min(max_val, self.x)),
            max(min_val, min(max_val, self.y)),
            max(min_val, min(max_val, self.z))
        )

    # Negación unaria (-v)
    def __neg__(self):
        """Devuelve el vector con sus tres componentes invertidas."""
        return Vector3D(-self.x, -self.y, -self.z)

    # Producto cruz (perpendicular a dos vectores)
    def cross(self, other):
        """Calcula el producto cruz entre este vector y otro vector 3D."""
        return Vector3D(
            self.y * other.z - self.z * other.y,
            self.z * other.x - self.x * other.z,
            self.x * other.y - self.y * other.x
        )

    # Magnitud al cuadrado (evita math.sqrt en pruebas de distancia)
    def length_squared(self) -> float:
        """Calcula la longitud al cuadrado del vector (v · v)."""
        return self.dot(self)

    # Componente perpendicular de este vector respecto a un eje unitario
    def reject(self, axis):
        """Proyecta el vector sobre el plano perpendicular al vector unitario `axis`."""
        return self - axis * self.dot(axis)
    
    # Reflexión de un vector respecto a una normal unitaria
    def reflect(self, normal):
        """Calcula la dirección reflejada aplicando R = I - 2 * (I · N) * N.

        Donde:
            I: Vector incidente (dirección del rayo entrante, `self`).
            N: Vector normal unitario perpendicular a la superficie.
            R: Vector reflejado resultante tras el rebote.
        """
        return self - normal * (2.0 * self.dot(normal))

    # Refracción de un vector según la Ley de Snell
    def refract(self, normal, eta: float):
        """Calcula el vector refractado (o None si hay reflexión interna total)."""
        cos_i = -max(-1.0, min(1.0, self.dot(normal)))
        k = 1.0 - eta * eta * (1.0 - cos_i * cos_i)
        if k < 0.0:
            return None
        return self * eta + normal * (eta * cos_i - math.sqrt(k))