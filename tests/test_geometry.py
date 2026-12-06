from src.geometry import Plane, Sphere, Cube, Cylinder, Triangle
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

# El rayo impacta en el interior del triángulo y devuelve la distancia t correcta.
def test_triangulo_interseccion_devuelve_t():
    triangle = Triangle(
        Vector3D(-1, -1, -3),
        Vector3D(1, -1, -3),
        Vector3D(0, 1, -3),
    )
    ray = Ray(Vector3D(0, 0, 0), Vector3D(0, 0, -1))

    assert triangle.intersect(ray) == 3.0

# El rayo pasa por fuera de los bordes del triángulo y devuelve None.
def test_triangulo_sin_interseccion_devuelve_none():
    triangle = Triangle(
        Vector3D(-1, -1, -3),
        Vector3D(1, -1, -3),
        Vector3D(0, 1, -3),
    )
    ray = Ray(Vector3D(2, 2, 0), Vector3D(0, 0, -1))

    assert triangle.intersect(ray) is None

# La normal del triángulo es unitaria y perpendicular a su superficie.
def test_normal_de_triangulo_es_unitaria():
    triangle = Triangle(
        Vector3D(-1, -1, -3),
        Vector3D(1, -1, -3),
        Vector3D(0, 1, -3),
    )

    assert triangle.normal_at(Vector3D(0, 0, -3)) == Vector3D(0, 0, 1)

# El rayo golpea la cara frontal de un cubo de lado 2 centrado en (0, 0, -5).
def test_cubo_interseccion_devuelve_t_mas_cercano():
    cube = Cube(Vector3D(0, 0, -5), 2)
    ray = Ray(Vector3D(0, 0, 0), Vector3D(0, 0, -1))

    assert cube.intersect(ray) == 4.0

# El rayo pasa a un costado del cubo sin tocarlo.
def test_cubo_sin_interseccion_devuelve_none():
    cube = Cube(Vector3D(0, 0, -5), 2)
    ray = Ray(Vector3D(3, 0, 0), Vector3D(0, 0, -1))

    assert cube.intersect(ray) is None

# En cada cara del cubo, la normal apunta perpendicularmente hacia afuera.
def test_normal_de_cubo_por_cara():
    cube = Cube(Vector3D(0, 0, -5), 2)

    assert cube.normal_at(Vector3D(0, 0, -4)) == Vector3D(0, 0, 1)
    assert cube.normal_at(Vector3D(-1, 0, -5)) == Vector3D(-1, 0, 0)
    assert cube.normal_at(Vector3D(0, 1, -5)) == Vector3D(0, 1, 0)

# El rayo golpea el cuerpo lateral de un cilindro de radio 1 y altura 4 en (0, 0, -5).
def test_cilindro_interseccion_cuerpo_lateral():
    cylinder = Cylinder(Vector3D(0, 0, -5), radius=1.0, height=4.0)
    ray = Ray(Vector3D(0, 0, 0), Vector3D(0, 0, -1))

    assert cylinder.intersect(ray) == 4.0

# El rayo apunta por encima de la altura del cilindro y no lo intersecta.
def test_cilindro_sin_interseccion_fuera_de_altura():
    cylinder = Cylinder(Vector3D(0, 0, -5), radius=1.0, height=4.0)
    ray = Ray(Vector3D(0, 3, 0), Vector3D(0, 0, -1))

    assert cylinder.intersect(ray) is None

# El rayo cae verticalmente sobre la tapa superior del cilindro.
def test_cilindro_interseccion_tapa_superior():
    cylinder = Cylinder(Vector3D(0, 0, -5), radius=1.0, height=4.0)
    ray = Ray(Vector3D(0, 5, -5), Vector3D(0, -1, 0))

    assert cylinder.intersect(ray) == 3.0
    assert cylinder.normal_at(Vector3D(0, 2, -5)) == Vector3D(0, 1, 0)
