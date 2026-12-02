import pytest

from src.camera import Camera
from src.vector import Vector3D
from src.ray import Ray


# Fixture que crea una cámara con una configuración inicial.
# Una fixture permite reutilizar los mismos datos en diferentes pruebas.
@pytest.fixture
def camara():
    return Camera(
        posicion=Vector3D(0, 0, 0),  # La cámara se encuentra en el origen.
        mira_a=Vector3D(0, 0, -1),   # La cámara apunta hacia el eje Z negativo.
        fov=90,                      # Campo de visión de 90 grados.
        ancho=100,                   # Ancho de la imagen en píxeles.
        alto=100                     # Alto de la imagen en píxeles.
    )


# Comprueba que la cámara se cree correctamente
# y que conserve las dimensiones y el campo de visión indicados.
def test_crear_camara(camara):
    assert camara.ancho == 100
    assert camara.alto == 100
    assert camara.fov == 90


# Comprueba que el rayo generado para un píxel cercano al centro
# de la imagen sea un objeto de tipo Ray, que comience en la posición
# de la cámara y que apunte hacia el eje Z negativo.
def test_direccion_central(camara):
    rayo = camara.generate_ray(49, 49)

    assert isinstance(rayo, Ray)
    assert rayo.origin == Vector3D(0, 0, 0)
    assert rayo.direction.z < 0


# Comprueba que al generar un rayo desde el extremo derecho
# de la imagen, su dirección tenga una componente X positiva.
def test_rayo_derecha(camara):
    rayo = camara.generate_ray(99, 49)

    assert rayo.direction.x > 0


# Comprueba que al generar un rayo desde el extremo izquierdo
# de la imagen, su dirección tenga una componente X negativa.
def test_rayo_izquierda(camara):
    rayo = camara.generate_ray(0, 49)

    assert rayo.direction.x < 0


# Comprueba que un rayo generado desde la parte superior
# de la imagen tenga una componente Y positiva.
def test_rayo_arriba(camara):
    rayo = camara.generate_ray(49, 0)

    assert rayo.direction.y > 0


# Comprueba que un rayo generado desde la parte inferior
# de la imagen tenga una componente Y negativa.
def test_rayo_abajo(camara):
    rayo = camara.generate_ray(49, 99)

    assert rayo.direction.y < 0


# Comprueba que el método generate_ray rechace coordenadas
# que se encuentran fuera de los límites de la imagen.
# pytest.raises verifica que se produzca un ValueError.
def test_coordenadas_fuera_de_imagen(camara):
    with pytest.raises(ValueError):
        camara.generate_ray(100, 50)


# Comprueba que la cámara no permita crear una imagen
# con un ancho igual a cero.
def test_ancho_invalido():
    with pytest.raises(ValueError):
        Camera(Vector3D(0, 0, 0), Vector3D(0, 0, -1), 90, 0, 100)


# Comprueba que la cámara rechace un campo de visión
# de 180 grados, porque el valor debe ser menor que 180.
def test_fov_invalido():
    with pytest.raises(ValueError):
        Camera(Vector3D(0, 0, 0), Vector3D(0, 0, -1), 180, 100, 100)


# Comprueba que no se pueda crear una cámara cuya posición
# sea exactamente igual al punto hacia donde intenta mirar.
def test_posicion_y_mira_iguales():
    with pytest.raises(ValueError):
        Camera(Vector3D(0, 0, 0), Vector3D(0, 0, 0), 90, 100, 100)


# Comprueba el cálculo del tamaño del plano de imagen
# cuando la imagen tiene una proporción de 2:1.
# Con un FOV de 90 grados, half_width debe ser aproximadamente 1.
# Como el ancho es el doble del alto, half_height debe ser aproximadamente 0.5.
# pytest.approx permite comparar números decimales considerando
# pequeñas diferencias de precisión.
def test_fov_horizontal():
    camara = Camera(
        posicion=Vector3D(0, 0, 0),
        mira_a=Vector3D(0, 0, -1),
        fov=90,
        ancho=200,
        alto=100
    )

    assert camara.half_width == pytest.approx(1.0)
    assert camara.half_height == pytest.approx(0.5)