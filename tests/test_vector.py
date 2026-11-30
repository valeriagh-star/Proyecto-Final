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