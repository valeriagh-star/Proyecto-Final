import pytest

from src.renderer import write_ppm,renderizar, _hay_sombra
from src.vector import Vector3D
from src.scene import Escena, ConfigImagen, ConfigCamara, Luz, DatosEsfera, DatosPlano, DatosCilindro, DatosCubo, DatosTriangulo
from src.geometry import Sphere 


# Comprueba que write_ppm cree correctamente el archivo de imagen.
def test_write_ppm_creates_file(tmp_path):
    # Creamos una matriz con un solo píxel de color rojo.
    pixel_matrix = [
        [Vector3D(1, 0, 0)]
    ]

    # Indicamos dónde se guardará el archivo.
    output_path = tmp_path / "imagen.ppm"

    # Llamamos a la función para generar la imagen.
    write_ppm(pixel_matrix, output_path)

    # Comprobamos que el archivo realmente exista.
    assert output_path.exists()


# Comprueba que el archivo PPM tenga las dimensiones correctas
# y que incluya la información necesaria en su encabezado.
def test_write_ppm_writes_correct_dimensions(tmp_path):
    # Creamos una imagen de 2 filas por 2 columnas con diferentes colores.
    pixel_matrix = [
        [Vector3D(1, 0, 0), Vector3D(0, 1, 0)],
        [Vector3D(0, 0, 1), Vector3D(1, 1, 1)]
    ]

    output_path = tmp_path / "imagen.ppm"

    write_ppm(pixel_matrix, output_path)

    # Leemos el contenido del archivo y separamos cada línea.
    contenido = output_path.read_text(encoding="utf-8")
    lineas = contenido.splitlines()

    # Comprobamos el formato, las dimensiones y el valor máximo de color.
    assert lineas[0] == "P3"
    assert lineas[1] == "2 2"
    assert lineas[2] == "255"


# Comprueba que los colores RGB se conviertan correctamente
# al escribirlos en el archivo PPM.
def test_write_ppm_writes_correct_colors(tmp_path):
    # Creamos tres píxeles: uno rojo, uno verde y uno azul.
    pixel_matrix = [
        [
            Vector3D(1, 0, 0),  
            Vector3D(0, 1, 0),
            Vector3D(0, 0, 1)     
        ]
    ]

    output_path = tmp_path / "imagen.ppm"
    write_ppm(pixel_matrix, output_path)

    # Leemos las líneas del archivo generado.
    contenido = output_path.read_text(encoding="utf-8")
    lineas = contenido.splitlines()

    # Comprobamos que cada color se haya convertido a sus valores RGB.
    assert lineas[3] == "255 0 0"
    assert lineas[4] == "0 255 0"
    assert lineas[5] == "0 0 255"


# Comprueba que se escriban todos los píxeles de la matriz,
# sin que falte ninguno.
def test_write_ppm_writes_all_pixels(tmp_path):
    # Creamos una imagen de 2 filas y 2 columnas.
    pixel_matrix = [
        [Vector3D(1, 0, 0), Vector3D(0, 1, 0)],
        [Vector3D(0, 0, 1), Vector3D(1, 1, 1)]
    ]

    output_path = tmp_path / "imagen.ppm"

    write_ppm(pixel_matrix, output_path)

    contenido = output_path.read_text(encoding="utf-8")
    lineas = contenido.splitlines()

    # El archivo debe tener 7 líneas:
    # 3 del encabezado y 4 correspondientes a los píxeles.
    assert len(lineas) == 7


# Comprueba que la función rechace una matriz vacía,
# ya que no se puede generar una imagen sin píxeles.
def test_write_ppm_rejects_empty_matrix(tmp_path):
    output_path = tmp_path / "imagen-ppm"

    # Esperamos que se produzca un ValueError al enviar una matriz vacía.
    with pytest.raises(ValueError):
        write_ppm([], output_path)


# Comprueba que la función rechace matrices cuyas filas
# tengan diferentes cantidades de píxeles.
def test_write_ppm_rejects_rows_with_different_widths(tmp_path):
    # La primera fila tiene dos píxeles y la segunda solamente uno.
    pixel_matrix = [
        [Vector3D(1, 0, 0), Vector3D(0, 1, 0)],
        [Vector3D(0, 0, 1)]
    ]
    output_path = tmp_path / "imagen.ppm"

    # La matriz no es rectangular, por lo que esperamos un ValueError.
    with pytest.raises(ValueError):
        write_ppm(pixel_matrix, output_path)


# Comprueba que los valores de los colores se mantengan
# dentro del rango permitido antes de escribirlos.
def test_write_ppm_clamps_colors(tmp_path):
    # Utilizamos valores menores que 0 y mayores que 1
    # para comprobar que se ajusten correctamente.
    pixel_matrix = [
        [Vector3D(-0.5, 0.5, 1.5)]
    ]

    output_path = tmp_path / "imagen.ppm"

    write_ppm(pixel_matrix, output_path)

    contenido = output_path.read_text(encoding="utf-8")
    lineas = contenido.splitlines()

    # El rojo se limita a 0, el verde se convierte a 128
    # y el azul se limita a 255.
    assert lineas[3] == "0 128 255"


# Comprueba que se pueda generar una imagen que tenga
# solamente una fila de píxeles.
def test_write_ppm_single_row(tmp_path):
    pixel_matrix = [
        [Vector3D(1, 0, 0), Vector3D(0, 1, 0),
         Vector3D(0, 0, 1)]
    ]

    output_path = tmp_path / "imagen.ppm"

    write_ppm(pixel_matrix, output_path)

    lineas = output_path.read_text(encoding="utf-8").splitlines()

    # Comprobamos que el ancho sea 3 y el alto sea 1.
    assert lineas[1] == "3 1"


# Comprueba que se pueda generar una imagen que tenga
# solamente una columna de píxeles.
def test_write_ppm_single_column(tmp_path):
    pixel_matrix = [
        [Vector3D(1, 0, 0)],
        [Vector3D(0, 1, 0)],
        [Vector3D(0, 0, 1)]
    ]

    output_path = tmp_path / "imagen.ppm"

    write_ppm(pixel_matrix, output_path)

    lineas = output_path.read_text(encoding="utf-8").splitlines()

    # Comprobamos que el ancho sea 1 y el alto sea 3.
    assert lineas[1] == "1 3"


# Comprueba que renderizar pueda generar una imagen
# cuando la escena no contiene ningún objeto.
def test_renderizar_escena_sin_objetos(tmp_path):
    # Creamos una escena con una cámara, un fondo y una luz,
    # pero sin esferas ni planos.
    escena = Escena(
        imagen=ConfigImagen(ancho=2, alto=2),
        camara=ConfigCamara(
            posicion=Vector3D(0, 0, 0),
            mira_a=Vector3D(0, 0, -1),
            fov=90
        ),
        fondo=Vector3D(0.2, 0.4, 0.6),
        luz_ambiental=0.1,
        luces=[
            Luz(
                posicion=Vector3D(0, 5, 0),
                            intensidad=1.0
            )
        ],
        objetos=[]
    )

    archivo = tmp_path / "imagen.ppm"
    renderizar(escena, archivo)

    contenido = archivo.read_text(encoding="utf-8").splitlines()

    # Comprobamos que se haya generado un archivo PPM de 2 por 2.
    assert contenido[0] == "P3"
    assert contenido[1] == "2 2"
    assert contenido[2] == "255"

    # Obtenemos las líneas donde están escritos los colores.
    colores = contenido[3:]

    # Debe existir un color por cada uno de los cuatro píxeles.
    assert len(colores) == 4

    # Como no hay objetos, todos los píxeles deben tener el color de fondo.
    for color in colores:
        assert color == "51 102 153"


# Comprueba que una esfera se renderice correctamente
# utilizando únicamente la iluminación ambiental.
def test_renderizar_esfera_con_color_ambiental(tmp_path):
    # Creamos una escena con una esfera roja.
    # La luz ambiental está al máximo y la luz directa tiene intensidad cero.
    escena = Escena(
        imagen=ConfigImagen(ancho=3, alto=3),
        camara=ConfigCamara(
            posicion=Vector3D(0, 0, 0),
            mira_a=Vector3D(0, 0, -1),
            fov=90
        ),
        fondo=Vector3D(0, 0, 0),
        luz_ambiental=1.0,
        luces=[
            Luz(
                posicion=Vector3D(0, 5, 0),
                intensidad=0.0
            )
        ],
        objetos=[
            DatosEsfera(
                tipo="esfera",
                centro=Vector3D(0, 0, -3),
                radio=1,
                color=Vector3D(1, 0, 0)
            )
        ]
    )

    archivo = tmp_path / "esfera.ppm"

    renderizar(escena, archivo)

    contenido = archivo.read_text(encoding="utf-8").splitlines()

    # Comprobamos que se haya generado una imagen de 3 por 3.
    assert contenido[0] == "P3"
    assert contenido[1] == "3 3"

    colores = contenido[3:]

    # Comprobamos que al menos un píxel de la esfera sea rojo.
    assert "255 0 0" in colores


# Comprueba que la esfera reciba iluminación difusa
# y que el cálculo del color se refleje en la imagen.
def test_renderizar_esfera_con_iluminacion_difusa(tmp_path):
    # Creamos una escena con una esfera roja y una luz directa.
    # La iluminación ambiental se establece en cero para comprobar
    # el efecto de la iluminación difusa.
    escena = Escena(
        imagen=ConfigImagen(ancho=3, alto=3),
        camara=ConfigCamara(
            posicion=Vector3D(0, 0, 0),
            mira_a=Vector3D(0, 0, -1),
            fov=90
        ),
        fondo=Vector3D(0, 0, 0),
        luz_ambiental=0.0,
        luces=[
            Luz(
                posicion=Vector3D(0, 0, 0),
                intensidad=1.0
            )
        ],
        objetos=[
            DatosEsfera(
                tipo="esfera",
                centro=Vector3D(0, 0, -3),
                radio=1,
                color=Vector3D(1, 0, 0)
            )
        ]
    )

    archivo = tmp_path / "difusa.ppm"

    renderizar(escena, archivo)

    contenido = archivo.read_text(encoding="utf-8").splitlines()
    colores = contenido[3:]

    # Comprobamos que exista al menos un píxel rojo en la imagen.
    assert "255 0 0" in colores


# Comprueba que la función _hay_sombra devuelva True
# cuando una esfera se encuentra entre el punto y la luz.
def test_hay_sombra_cuando_un_objeto_bloquea_la_luz():
    # Definimos el punto de la superficie y su normal.
    punto = Vector3D(0, 0, 0)
    normal = Vector3D(0, 0, 1)

    # La luz se encuentra en dirección al eje Z positivo.
    direccion_luz = Vector3D(0, 0, 1)
    distancia_luz = 10

    # Colocamos una esfera entre el punto y la luz.
    esfera = Sphere(
        Vector3D(0, 0, 5),
        1
    )

    objetos = [(esfera, None)]

    # Comprobamos si la esfera bloquea el camino de la luz.
    resultado = _hay_sombra(
        punto,
        normal,
        direccion_luz,
        distancia_luz,
        objetos
    )

    # Como existe un obstáculo, el resultado debe ser True.
    assert resultado is True


# Comprueba que _hay_sombra devuelva False
# cuando no existe ningún objeto que bloquee la luz.
def test_no_hay_sombra_cuando_no_hay_obstaculos():
    punto = Vector3D(0, 0, 0)
    normal = Vector3D(0, 0, 1)
    direccion_luz = Vector3D(0, 0, 1)
    distancia_luz = 10

    # La lista está vacía porque no hay objetos en el camino de la luz.
    objetos = []

    resultado = _hay_sombra(
        punto,
        normal,
        direccion_luz,
        distancia_luz,
        objetos
    )

    # Al no encontrar obstáculos, el resultado debe ser False.
    assert resultado is False


# Comprueba que un plano se pueda renderizar correctamente
# utilizando la iluminación ambiental.
def test_renderizar_plano_con_color_ambiental(tmp_path):
    # Creamos una escena con un plano de color verde.
    # La iluminación ambiental está al máximo y la luz directa
    # tiene intensidad cero.
    escena = Escena(
        imagen=ConfigImagen(ancho=3, alto=3),
        camara=ConfigCamara(
            posicion=Vector3D(0, 0, 0),
            mira_a=Vector3D(0, 0, -1),
            fov=90
        ),
        fondo=Vector3D(0, 0, 0),
        luz_ambiental=1.0,
        luces=[
            Luz(
                posicion=Vector3D(0, 5, 0),
                intensidad=0.0
            )
        ],
        objetos=[
            DatosPlano(
                tipo="plano",
                punto=Vector3D(0, 0, -3),
                normal=Vector3D(0, 0, 1),
                color=Vector3D(0, 1, 0)
            )
        ]
    )

    archivo = tmp_path / "plano.ppm"

    renderizar(escena, archivo)

    contenido = archivo.read_text(encoding="utf-8").splitlines()
    colores = contenido[3:]

    # Comprobamos el formato y las dimensiones de la imagen.
    assert contenido[0] == "P3"
    assert contenido[1] == "3 3"

    # Comprobamos que el plano aparezca con su color verde.
    assert "0 255 0" in colores

# Comprueba que las nuevas figuras (triángulo, cubo y cilindro)
# se instancien y se rendericen correctamente en la escena.
def test_renderizar_triangulo_cubo_y_cilindro(tmp_path):
    escena = Escena(
        imagen=ConfigImagen(ancho=5, alto=5),
        camara=ConfigCamara(
            posicion=Vector3D(0, 0, 0),
            mira_a=Vector3D(0, 0, -1),
            fov=90,
        ),
        fondo=Vector3D(0, 0, 0),
        luz_ambiental=1.0,
        luces=[
            Luz(posicion=Vector3D(0, 5, 0), intensidad=0.0)
        ],
        objetos=[
            DatosTriangulo(
                tipo="triangulo",
                v0=Vector3D(-0.5, -0.5, -3),
                v1=Vector3D(0.5, -0.5, -3),
                v2=Vector3D(0.0, 0.5, -3),
                color=Vector3D(1, 0, 0),
            ),
            DatosCubo(
                tipo="cubo",
                centro=Vector3D(-2.0, 0, -3),
                tamano=1.0,
                color=Vector3D(0, 1, 0),
            ),
            DatosCilindro(
                tipo="cilindro",
                centro=Vector3D(2.0, 0, -3),
                radio=0.5,
                altura=1.0,
                eje=Vector3D(0, 1, 0),
                color=Vector3D(0, 0, 1),
            ),
        ],
    )

    archivo = tmp_path / "nuevas_figuras.ppm"
    renderizar(escena, archivo)

    contenido = archivo.read_text(encoding="utf-8").splitlines()
    colores = contenido[3:]

    assert "255 0 0" in colores  # Triángulo rojo
    assert "0 255 0" in colores  # Cubo verde
    assert "0 0 255" in colores  # Cilindro azul

# Comprueba que un objeto transparente refracte el rayo y deje ver el color del objeto situado detrás de él.
def test_renderizar_esfera_transparente_con_refraccion(tmp_path):
    escena = Escena(
        imagen=ConfigImagen(ancho=3, alto=3),
        camara=ConfigCamara(
            posicion=Vector3D(0, 0, 0),
            mira_a=Vector3D(0, 0, -1),
            fov=90,
        ),
        fondo=Vector3D(0, 0, 0),
        luz_ambiental=1.0,
        luces=[Luz(posicion=Vector3D(0, 5, 0), intensidad=0.0)],
        objetos=[
            # Esfera frontal completamente transparente (vidrio, ior=1.5)
            DatosEsfera(
                tipo="esfera",
                centro=Vector3D(0, 0, -2),
                radio=0.8,
                color=Vector3D(0, 0, 0),
                transparencia=1.0,
                ior=1.5,
            ),
            # Plano trasero azul visible a través de la esfera refractiva
            DatosPlano(
                tipo="plano",
                punto=Vector3D(0, 0, -5),
                normal=Vector3D(0, 0, 1),
                color=Vector3D(0, 0, 1),
            ),
        ],
    )

    archivo = tmp_path / "refraccion.ppm"
    renderizar(escena, archivo)

    contenido = archivo.read_text(encoding="utf-8").splitlines()
    colores = contenido[3:]

    # El rayo central atraviesa la esfera transparente e impacta el plano azul
    assert "0 0 255" in colores
