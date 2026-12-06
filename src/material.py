from src.vector import Vector3D


class Material:
    """
    Representa el material de un objeto y calcula su iluminación
    y propiedades de refracción (transparencia e índice de refracción).
    """

    def __init__(self, color, ambient=0.1, transparency=0.0, ior=1.0):
        self.color = color
        self.ambient = float(ambient)
        self.transparency = max(0.0, min(1.0, float(transparency)))
        self.ior = float(ior)

    def calculate_lighting(self, normal, lights):
        """
        Calcula la iluminación ambiental y difusa de una superficie
        mediante el modelo de Lambert.

        Args:
            normal (Vector3D): Vector normal de la superficie.
            lights: Lista de tuplas (direccion, intensidad, visible):
                - direccion (Vector3D): Dirección desde el punto de
                  la superficie hacia la fuente de luz.
                - intensidad (float): Intensidad de la fuente de luz.
                - visible (bool): Indica si la fuente de luz es visible
                  desde el punto de la superficie.

        Returns:
            Vector3D: Color resultante con cada componente limitada
            al intervalo [0, 1].
        """

        normal = normal.normalize()

        # Contribución inicial de la iluminación ambiental.
        resultado = self.color * self.ambient

        for direccion, intensidad, visible in lights:

            # Las fuentes de luz bloqueadas por sombras no contribuyen.
            if not visible:
                continue

            direccion = direccion.normalize()

            # Calcula el factor difuso según el modelo de Lambert.
            # Se descartan los valores negativos para evitar iluminación
            # proveniente de fuentes situadas detrás de la superficie.
            factor = max(normal.dot(direccion), 0.0)

            # Acumula la contribución difusa de la fuente de luz.
            resultado += self.color * (intensidad * factor)

        # Restringe los componentes del color al intervalo [0,1].
        return resultado.clamp()
