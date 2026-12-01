from src.geometry import Plane, Sphere
from src.ray import Ray
from src.vector import Vector3D

# El rayo impacta la esfera y se devuelve el cruce más cercano.
def test_esfera_interseccion_devuelve_t_mas_cercano():
    sphere = Sphere(Vector3D(0, 0, -5), 1)
    ray = Ray(Vector3D(0, 0, 0), Vector3D(0, 0, -1))

    assert sphere.intersect(ray) == 4.0

# El rayo va en otra dirección y no toca la esfera.
def test_esfera_sin_interseccion_devuelve_none():
    sphere = Sphere(Vector3D(0, 0, -5), 1)
    ray = Ray(Vector3D(0, 0, 0), Vector3D(0, 1, 0))

    assert sphere.intersect(ray) is None

# El rayo empieza dentro de la esfera y encuentra su superficie al avanzar.
def test_esfera_desde_dentro_devuelve_interseccion_hacia_adelante():
    sphere = Sphere(Vector3D(0, 0, 0), 2)
    ray = Ray(Vector3D(0, 0, 0), Vector3D(1, 0, 0))

    assert sphere.intersect(ray) == 2.0

# En el punto superior de la esfera, la normal apunta hacia arriba.
def test_normal_de_esfera_es_unitaria_y_apunta_hacia_afuera():
    sphere = Sphere(Vector3D(0, 0, 0), 2)

    assert sphere.normal_at(Vector3D(0, 2, 0)) == Vector3D(0, 1, 0)

# El rayo cruza el plano después de avanzar dos unidades.
def test_plano_interseccion_devuelve_t():
    plane = Plane(Vector3D(0, 0, -2), Vector3D(0, 0, 1))
    ray = Ray(Vector3D(0, 0, 0), Vector3D(0, 0, -1))

    assert plane.intersect(ray) == 2.0

# El rayo avanza paralelo al plano, así que no lo cruza.
def test_plano_paralelo_no_tiene_interseccion():
    plane = Plane(Vector3D(0, 0, -2), Vector3D(0, 0, 1))
    ray = Ray(Vector3D(0, 0, 0), Vector3D(1, 0, 0))

    assert plane.intersect(ray) is None

# El plano queda detrás del origen y el rayo avanza en sentido contrario.
def test_plano_detras_del_rayo_no_tiene_interseccion():
    plane = Plane(Vector3D(0, 0, 2), Vector3D(0, 0, 1))
    ray = Ray(Vector3D(0, 0, 0), Vector3D(0, 0, -1))

    assert plane.intersect(ray) is None

# Aunque se proporcione una normal de longitud 3, el plano la normaliza.
def test_normal_de_plano_es_constante_y_unitaria():
    plane = Plane(Vector3D(0, 0, -2), Vector3D(0, 0, 3))

    assert plane.normal_at(Vector3D(10, 5, -2)) == Vector3D(0, 0, 1)
