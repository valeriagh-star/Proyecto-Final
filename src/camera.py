import math

from src.vector import Vector3D
from src.ray import Ray


class Camera:
    """
    Representa la cámara desde la cual se observa la escena.

    Se encarga de calcular la orientación de la cámara y generar
    los rayos que atraviesan cada píxel de la imagen.
    """

    def __init__(self, posicion, mira_a, fov, ancho, alto):
        """
        Inicializa la cámara y calcula su orientación y campo de visión.

        posicion: punto donde se encuentra la cámara.
        mira_a: punto hacia donde está mirando.
        fov: campo de visión expresado en grados.
        ancho: cantidad de píxeles horizontales.
        alto: cantidad de píxeles verticales.
        """
        # Comprobamos que las dimensiones de la imagen sean positivas.
        if ancho <= 0 or alto <= 0:
            raise ValueError("El ancho y el alto deben ser positivos.")

        # El campo de visión debe ser mayor que 0 y menor que 180 grados.
        if fov <= 0 or fov >= 180:
            raise ValueError("El FOV debe estar entre 0 y 180 grados.")

        # Evitamos que la cámara intente mirar desde una posición hacia sí misma.
        if posicion == mira_a:
            raise ValueError("La posición y el punto de mira no pueden ser iguales.")

        # Guardamos los datos principales de la cámara.
        self.posicion = posicion
        self.mira_a = mira_a
        self.fov = fov
        self.ancho = ancho
        self.alto = alto

        # Calculamos la dirección hacia donde mira la cámara.
        # Restamos la posición al punto de mira y normalizamos el resultado.
        # Así obtenemos un vector unitario llamado forward.
        self.forward = (mira_a - posicion).normalize()

        # Vector que representa la dirección vertical del mundo.
        # Se utiliza como referencia para orientar la cámara.
        world_up = Vector3D(0, 1, 0)

        # Calculamos la orientación horizontal de la cámara.
        # El producto cruz entre forward y world_up permite obtener
        # un vector perpendicular que representa la derecha de la cámara.
        self.right = self._cross(self.forward, world_up).normalize()

        # Si la cámara apunta verticalmente, usamos otro vector de referencia.
        # Esto evita que el producto cruz genere un vector de longitud cero.
        if self.right.norm() == 0:
            world_up = Vector3D(0, 0, 1)
            self.right = self._cross(self.forward, world_up).normalize()

        # Calculamos el vector up, que representa la dirección vertical
        # propia de la cámara. Se obtiene mediante otro producto cruz.
        self.up = self._cross(self.right, self.forward).normalize()

        # Calculamos el tamaño del plano de imagen.
        # El aspect ratio representa la proporción entre ancho y alto.
        self.aspect_ratio = ancho / alto

        # Convertimos el campo de visión de grados a radianes.
        # Después calculamos la mitad del ancho del plano de imagen
        # utilizando la tangente de la mitad del ángulo.
        self.half_width = math.tan(math.radians(fov) / 2)

        # Calculamos la mitad de la altura del plano de imagen
        # tomando en cuenta la proporción de la imagen.
        self.half_height = self.half_width / self.aspect_ratio

    def _cross(self, a, b):
        """
        Calcula el producto cruz de dos vectores.

        Recibe dos vectores y devuelve uno perpendicular a ambos.
        Este cálculo se utiliza para determinar la orientación de la cámara.
        """
        return Vector3D(
            a.y * b.z - a.z * b.y,
            a.z * b.x - a.x * b.z,
            a.x * b.y - a.y * b.x
        )

    def generate_ray(self, x, y):
        """
        Genera un rayo que atraviesa el centro del píxel (x, y).

        Recibe las coordenadas del píxel y calcula la dirección
        en la que debe viajar el rayo desde la posición de la cámara.
        """
        # Verificamos que las coordenadas estén dentro de los límites
        # de la imagen. Si están fuera, generamos un error.
        if not (0 <= x < self.ancho and 0 <= y < self.alto):
            raise ValueError("Las coordenadas del píxel están fuera de la imagen.")

        # Convertimos las coordenadas del píxel a valores entre -1 y 1.
        # Sumamos 0.5 para utilizar el centro del píxel y no sus bordes.
        # La coordenada vertical se invierte para que la parte superior
        # de la imagen corresponda con los valores positivos.
        u = 2 * ((x + 0.5) / self.ancho) - 1
        v = 1 - 2 * ((y + 0.5) / self.alto)

        # Ajustamos las coordenadas al campo de visión.
        # Combinamos los vectores forward, right y up para obtener
        # la dirección del rayo que corresponde al píxel solicitado.
        # Finalmente normalizamos la dirección para obtener un vector unitario.
        direccion = (
            self.forward
            + self.right * (u * self.half_width)
            + self.up * (v * self.half_height)
        ).normalize()

        # Creamos y devolvemos un rayo que comienza en la posición
        # de la cámara y viaja en la dirección calculada.
        return Ray(self.posicion, direccion)