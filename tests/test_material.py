from src.material import Material
from src.vector import Vector3D


def test_color_con_luz_completa():
    """
    Verifica que la iluminación ambiental y difusa
    se sumen cuando la luz incide directamente
    sobre la superficie.
    """
    material = Material(Vector3D(1, 0, 0), 0.1)

    luces = [(Vector3D(0, 0, 1), 0.5, True)]

    resultado = material.calculate_lighting(
        Vector3D(0, 0, 1), luces
    )

    assert resultado == Vector3D(0.6, 0, 0)


def test_color_solo_con_luz_ambiental():
    """
    Comprueba que únicamente se aplique la iluminación
    ambiental cuando la luz proviene de detrás
    de la superficie.
    """
    material = Material(Vector3D(1, 0, 0), 0.1)

    luces = [(Vector3D(0, 0, -1), 0.5, True)]

    resultado = material.calculate_lighting(
        Vector3D(0, 0, 1), luces
    )

    assert resultado == Vector3D(0.1, 0, 0)


def test_color_con_luz_perpendicular():
    """
    Verifica que una luz perpendicular a la normal
    no aporte iluminación difusa y que se conserve
    únicamente la contribución ambiental.
    """
    material = Material(Vector3D(1, 0, 0), 0.1)

    luces = [(Vector3D(1, 0, 0), 0.5, True)]

    resultado = material.calculate_lighting(
        Vector3D(0, 0, 1), luces
    )

    assert resultado == Vector3D(0.1, 0, 0)


def test_color_con_varias_luces():
    """
    Comprueba que las contribuciones difusas de varias
    fuentes de luz se acumulen junto con la iluminación
    ambiental.
    """
    material = Material(Vector3D(1, 0, 0), 0.1)

    luces = [
        (Vector3D(0, 0, 1), 0.4, True),
        (Vector3D(0, 0, 1), 0.3, True)
    ]

    resultado = material.calculate_lighting(
        Vector3D(0, 0, 1), luces
    )

    assert resultado == Vector3D(0.8, 0, 0)


def test_luz_bloqueada_por_sombra():
    """
    Verifica que una fuente de luz bloqueada no aporte
    iluminación difusa y que permanezca la contribución
    ambiental.
    """
    material = Material(Vector3D(1, 0, 0), 0.1)

    luces = [(Vector3D(0, 0, 1), 0.8, False)]

    resultado = material.calculate_lighting(
        Vector3D(0, 0, 1), luces
    )

    assert resultado == Vector3D(0.1, 0, 0)


def test_color_limitado():
    """
    Comprueba que el color resultante no supere el valor
    máximo permitido de 1 en sus componentes RGB.
    """
    material = Material(Vector3D(1, 0, 0), 0.2)

    luces = [(Vector3D(0, 0, 1), 2.0, True)]

    resultado = material.calculate_lighting(
        Vector3D(0, 0, 1), luces
    )

    assert resultado == Vector3D(1, 0, 0)
