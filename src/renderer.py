import math

from src.camera import Camera
from src.geometry import Sphere, Plane
from src.material import Material
from src.ray import Ray
from src.scene import DatosEsfera, DatosPlano
from src.vector import Vector3D

# Esta función prepara los objetos que vienen de la escena para poder
# utilizarlos durante el renderizado.
def _construir_objetos(escena):
    """
    Convierte los objetos de la escena en geometrías y les asigna sus materiales.

    Revisa qué tipo de objeto es cada uno, crea su geometría correspondiente
    y le asigna un material utilizando su color y la luz ambiental.
    """
    objetos = []

    # Recorremos todos los objetos que contiene la escena.
    for objeto in escena.objetos:

        # Si el objeto es una esfera, creamos su geometría
        # utilizando su centro y su radio.
        if isinstance(objeto, DatosEsfera):
            geometria = Sphere(objeto.centro, objeto.radio)

        # Si el objeto es un plano, creamos su geometría
        # utilizando un punto y su vector normal.
        elif isinstance(objeto, DatosPlano):
            geometria = Plane(objeto.punto, objeto.normal)

        # Creamos el material del objeto con su color y la luz ambiental.
        material = Material(
            objeto.color,
            escena.luz_ambiental
        )

        # Guardamos la geometría junto con su material para utilizarlos después.
        objetos.append((geometria, material))

    # Devolvemos la lista con todos los objetos preparados.
    return objetos


# Esta función comprueba si algún objeto bloquea la luz que llega
# a un punto de una superficie.
def _hay_sombra(punto, normal, direccion_luz, distancia_luz, objetos):
    """
    Comprueba si algún objeto bloquea la luz desde un punto.

    Devuelve True si encuentra un objeto entre el punto y la luz.
    Si no encuentra ninguno, devuelve False.
    """

    # Se utiliza una distancia muy pequeña para evitar errores
    # al lanzar el rayo desde la superficie de un objeto.
    epsilon = 1e-6

    # Desplazamos un poco el origen del rayo para evitar que vuelva
    # a detectar la misma superficie desde donde se está lanzando.
    desplazamiento = epsilon if normal.dot(direccion_luz) > 0 else -epsilon
    origen = punto + normal * desplazamiento

    # Creamos un rayo que sale del punto y apunta hacia la luz.
    rayo_sombra = Ray(origen, direccion_luz)

    # Revisamos si el rayo de sombra choca con alguno de los objetos.
    for geometria, material in objetos:
        distancia = geometria.intersect(rayo_sombra)

        # Si existe una intersección y ocurre antes de llegar a la luz,
        # significa que un objeto está bloqueando su iluminación.
        if distancia is not None and distancia < distancia_luz - epsilon:
            return True
        
    # Si ningún objeto bloquea el camino, no hay sombra en ese punto.
    return False


# Esta es la función principal que se encarga de generar la imagen.
def renderizar(escena, output_path):
    """
    Genera una imagen a partir de una escena y la guarda en formato PPM.

    Utiliza la cámara para lanzar rayos hacia cada píxel, busca los objetos
    que encuentra, calcula la iluminación y las sombras y guarda los colores
    obtenidos para formar la imagen final.
    """

    # Obtenemos el ancho y el alto de la imagen definidos en la escena.
    ancho = escena.imagen.ancho
    alto = escena.imagen.alto

    # CAMARA
    # Creamos la cámara con su posición, hacia dónde mira,
    # su campo de visión y las dimensiones de la imagen.
    camara = Camera(
        escena.camara.posicion,
        escena.camara.mira_a,
        escena.camara.fov,
        ancho,
        alto
    )

    # Preparamos las geometrías y los materiales de todos los objetos.
    objetos = _construir_objetos(escena)

    # Esta matriz almacenará los colores de todos los píxeles.
    pixel_matrix = []

    # Recorremos la imagen fila por fila.
    for y in range(alto):
        fila = []

        # Recorremos cada columna de la fila actual.
        for x in range(ancho):

            # Generamos un rayo desde la cámara hacia el píxel actual.
            rayo = camara.generate_ray(x, y)

            # Inicializamos la distancia con infinito para poder encontrar
            # la intersección más cercana entre el rayo y los objetos.
            distancia_cercana = float("inf")
            objeto_cercano = None

            # Revisamos si el rayo intersecta con alguno de los objetos.
            for geometria, material in objetos:
                distancia = geometria.intersect(rayo)

                # Si encontramos una intersección más cercana que la anterior,
                # guardamos su distancia y el objeto correspondiente.
                if distancia is not None and distancia < distancia_cercana:
                    distancia_cercana = distancia
                    objeto_cercano = (geometria, material)

            # Si el rayo no encuentra ningún objeto, agregamos
            # el color de fondo de la escena a ese píxel.
            if objeto_cercano is None:
                fila.append(escena.fondo)
                continue

            # Recuperamos la geometría y el material del objeto más cercano.
            geometria, material = objeto_cercano

            # Calculamos el punto exacto donde el rayo chocó con el objeto.
            punto = rayo.at(distancia_cercana)

            # Obtenemos la normal de la superficie en el punto de intersección.
            # Esta información se necesita para calcular cómo recibe la luz.
            normal = geometria.normal_at(punto)

            # Creamos una lista para guardar la información de las luces.
            luces = []

            # Recorremos todas las luces que existen en la escena.
            for luz in escena.luces:

                # Calculamos el vector que va desde el punto de intersección
                # hasta la posición de la luz.
                vector_luz = luz.posicion - punto

                # Obtenemos la distancia entre el punto y la luz.
                distancia_luz = vector_luz.norm()

                # Normalizamos el vector para obtener solamente su dirección.
                direccion_luz = vector_luz.normalize()

                # Comprobamos si algún objeto se encuentra entre el punto
                # y la luz, lo que provocaría que el punto quede en sombra.
                bloqueada = _hay_sombra(
                    punto,
                    normal,
                    direccion_luz,
                    distancia_luz,
                    objetos
                )

                # Guardamos la dirección de la luz, su intensidad
                # y si puede llegar al punto sin ser bloqueada.
                luces.append((
                    direccion_luz,
                    luz.intensidad,
                    not bloqueada
                ))

            # Calculamos el color final del punto tomando en cuenta
            # la normal de la superficie y la información de las luces.
            color = material.calculate_lighting(normal, luces)

            # Agregamos el color calculado a la fila actual.
            fila.append(color)

        # Cuando terminamos de recorrer una fila, la agregamos
        # a la matriz que contiene todos los píxeles de la imagen.
        pixel_matrix.append(fila)

    # Cuando ya tenemos todos los colores, llamamos a write_ppm
    # para guardar la imagen en el archivo indicado.
    write_ppm(pixel_matrix, output_path)


# Esta función se encarga de guardar la imagen en un archivo PPM.
def write_ppm(pixel_matrix, output_path):
    """
    Escribe una matriz de colores en un archivo PPM formato P3.

    Comprueba que la matriz tenga dimensiones válidas, convierte los colores
    al rango de 0 a 255 y escribe los valores RGB de cada píxel en el archivo.
    """

    # Verificamos que la matriz no esté vacía.
    # Si no contiene píxeles, no es posible generar la imagen.
    if not pixel_matrix:
        raise ValueError("La matriz de píxeles no puede estar vacía.")

    # Obtenemos las dimensiones de la imagen.
    # El alto corresponde al número de filas y el ancho al número de píxeles
    # que contiene la primera fila.
    height = len(pixel_matrix)
    width = len(pixel_matrix[0])

    # Verificamos que todas las filas tengan el mismo ancho.
    # Una matriz rectangular debe tener la misma cantidad de píxeles
    # en cada una de sus filas.
    if width == 0 or any(len(fila) != width for fila in pixel_matrix):
        raise ValueError("La matriz de píxeles debe ser rectangular y no estar vacía.")

    # Abrimos el archivo indicado en output_path para escribir la imagen.
    with open(output_path, "w", encoding="utf-8") as archivo:

        # P3 indica que el archivo utiliza el formato PPM en texto.
        archivo.write("P3\n")

        # Escribimos el ancho y el alto de la imagen.
        archivo.write(f"{width} {height}\n")

        # Indicamos que el valor máximo permitido para cada componente
        # de color será 255.
        archivo.write("255\n")

        # Recorremos cada fila de la matriz y después cada píxel.
        for fila in pixel_matrix:
            for color in fila:

                # Limitamos los componentes del color al rango de 0 a 1
                # para evitar valores fuera de los límites permitidos.
                color = color.clamp()

                # Convertimos los componentes del color al rango de 0 a 255.
                # x representa el rojo, y el verde y z el azul.
                # Multiplicamos por 255 y redondeamos para obtener enteros.
                rojo = round(color.x * 255)
                verde = round(color.y * 255)
                azul = round(color.z * 255)

                # Escribimos los tres componentes RGB del píxel en el archivo.
                archivo.write(f"{rojo} {verde} {azul}\n")