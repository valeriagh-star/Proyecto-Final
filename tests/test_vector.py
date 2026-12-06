# Pruebas unitarias para la clase Vector3D

import math
from src.vector import Vector3D

def test_operaciones_basicas():
    """Verifica suma, resta, multiplicación (izquierda/derecha) y división escalar."""
    v1 = Vector3D(1, 2, 3)
    v2 = Vector3D(4, 5, 6)
    
    assert v1 + v2 == Vector3D(5, 7, 9)
    assert v2 - v1 == Vector3D(3, 3, 3)
    # Comprueba conmutatividad en la multiplicación por escalar (__mul__ y __rmul__)
    assert v1 * 2 == Vector3D(2, 4, 6)
    assert 2 * v1 == Vector3D(2, 4, 6)
    assert v2 / 2 == Vector3D(2, 2.5, 3)

def test_producto_punto():
    """Valida el cálculo del producto punto (escalar) entre dos vectores 3D."""
    v1 = Vector3D(1, 2, 3)
    v2 = Vector3D(4, -5, 6)
    # (1*4) + (2*-5) + (3*6) = 4 - 10 + 18 = 12.0
    assert v1.dot(v2) == 12.0

def test_norma_y_normalizacion():
    """Comprueba el cálculo de magnitud euclidiana y la obtención del vector unitario."""
    v = Vector3D(3, 4, 0)
    assert v.norm() == 5.0
    
    # El vector normalizado debe mantener la dirección con longitud igual a 1.0
    v_unitario = v.normalize()
    assert math.isclose(v_unitario.norm(), 1.0)
    assert v_unitario == Vector3D(0.6, 0.8, 0.0)

def test_clamp():
    """Asegura que los valores de color fuera de [0.0, 1.0] se acoten a los límites."""
    col = Vector3D(1.5, -0.2, 0.5)
    assert col.clamp() == Vector3D(1.0, 0.0, 0.5)

def test_negacion_unaria():
    """Comprueba que el operador - (resta unaria) invierta correctamente las tres componentes."""
    v = Vector3D(1.5, -2.0, 3.25)
    assert -v == Vector3D(-1.5, 2.0, -3.25)
    assert -(-v) == v

def test_producto_cruz():
    """Valida el producto cruz (perpendicularidad y anticonmutatividad)."""
    i = Vector3D(1, 0, 0)
    j = Vector3D(0, 1, 0)
    k = Vector3D(0, 0, 1)

    assert i.cross(j) == k
    # Anticonmutatividad: j x i = -k
    assert j.cross(i) == -k
    # El producto cruz de un vector consigo mismo es el vector nulo
    assert i.cross(i) == Vector3D(0, 0, 0)

def test_length_squared_y_reject():
    """Verifica magnitud al cuadrado y proyección perpendicular sobre un eje."""
    v = Vector3D(3, 4, 0)
    assert math.isclose(v.length_squared(), 25.0)

    # Vector (3, 5, 0) proyectado perpendicularmente al eje Y (0, 1, 0) debe dejar solo X (3, 0, 0)
    vector_general = Vector3D(3, 5, 0)
    eje_y = Vector3D(0, 1, 0)
    assert vector_general.reject(eje_y) == Vector3D(3, 0, 0)

def test_reflexion():
    """Valida la dirección del rayo reflejado respecto a una normal unitaria."""
    incidente = Vector3D(1, -1, 0).normalize()
    normal = Vector3D(0, 1, 0)
    reflejado = incidente.reflect(normal)

    assert reflejado == Vector3D(1, 1, 0).normalize()

def test_refraccion():
    """Comprueba la Ley de Snell en incidencia normal y la reflexión interna total."""
    normal = Vector3D(0, 1, 0)

    # 1. Incidencia perpendicular (0 grados): el rayo no se desvía
    rayo_recto = Vector3D(0, -1, 0)
    refractado_recto = rayo_recto.refract(normal, eta=1.0 / 1.5)
    assert refractado_recto == Vector3D(0, -1, 0)

    # 2. Reflexión interna total (vidrio 1.5 -> aire 1.0 en ángulo rasante)
    rayo_rasante = Vector3D(0.9, -0.43588989, 0.0).normalize()
    assert rayo_rasante.refract(normal, eta=1.5 / 1.0) is None