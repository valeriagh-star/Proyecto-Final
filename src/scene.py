"""Módulo de lectura y validación de escenas en formato JSON.

Convierte la descripción textual de una escena (imagen, cámara, fondo,
luz ambiental, luces puntuales y objetos geométricos) en estructuras de
datos tipadas listas para el motor de ray tracing, usando Vector3D para
posiciones, normales y colores.
"""

from dataclasses import dataclass
import json
from pathlib import Path
from typing import List, Union

from src.vector import Vector3D


class SceneError(Exception):
    """Excepción controlada para errores al leer o validar un archivo de escena."""


@dataclass
class ConfigImagen:
    """Dimensiones en píxeles de la imagen de salida.

    Atributos:
        ancho: Número de columnas de la imagen (entero positivo).
        alto: Número de filas de la imagen (entero positivo).
    """

    ancho: int
    alto: int


@dataclass
class ConfigCamara:
    """Configuración de la cámara virtual en la escena 3D.

    Atributos:
        posicion: Coordenadas del origen de la cámara.
        mira_a: Punto hacia el que apunta la cámara.
        fov: Campo de visión horizontal en grados, dentro de (0, 180).
    """

    posicion: Vector3D
    mira_a: Vector3D
    fov: float


@dataclass
class Luz:
    """Fuente de luz puntual en la escena.

    Atributos:
        posicion: Coordenadas de la fuente de luz en el espacio 3D.
        intensidad: Intensidad luminosa (valor real mayor o igual a 0).
    """

    posicion: Vector3D
    intensidad: float


@dataclass
class DatosEsfera:
    """Datos geométricos y de color de una esfera.

    Atributos:
        tipo: Identificador del tipo de objeto ("esfera").
        centro: Coordenadas del centro de la esfera.
        radio: Radio de la esfera (valor positivo).
        color: Color RGB normalizado en el intervalo [0, 1].
    """

    tipo: str
    centro: Vector3D
    radio: float
    color: Vector3D
    transparencia: float = 0.0
    ior: float = 1.0


@dataclass
class DatosPlano:
    """Datos geométricos y de color de un plano infinito.

    Atributos:
        tipo: Identificador del tipo de objeto ("plano").
        punto: Un punto cualquiera que pertenece al plano.
        normal: Vector normal unitario del plano.
        color: Color RGB normalizado en el intervalo [0, 1].
    """

    tipo: str
    punto: Vector3D
    normal: Vector3D
    color: Vector3D
    transparencia: float = 0.0
    ior: float = 1.0


@dataclass
class DatosTriangulo:
    """Datos geométricos y ópticos de un triángulo definido por tres vértices.

    Atributos:
        tipo: Identificador del tipo de objeto ("triangulo").
        v0: Coordenadas del primer vértice.
        v1: Coordenadas del segundo vértice.
        v2: Coordenadas del tercer vértice.
        color: Color RGB normalizado en el intervalo [0, 1].
        transparencia: Fracción de luz transmitida por refracción en [0, 1].
        ior: Índice de refracción del material (>= 1.0).
    """

    tipo: str
    v0: Vector3D
    v1: Vector3D
    v2: Vector3D
    color: Vector3D
    transparencia: float = 0.0
    ior: float = 1.0


@dataclass
class DatosCubo:
    """Datos geométricos y ópticos de un cubo o caja alineada a los ejes (AABB).

    Atributos:
        tipo: Identificador del tipo de objeto ("cubo").
        centro: Coordenadas del centro del cubo.
        tamano: Longitud uniforme de lado (float) o dimensiones [dx, dy, dz] (Vector3D).
        color: Color RGB normalizado en el intervalo [0, 1].
        transparencia: Fracción de luz transmitida por refracción en [0, 1].
        ior: Índice de refracción del material (>= 1.0).
    """

    tipo: str
    centro: Vector3D
    tamano: Union[float, Vector3D]
    color: Vector3D
    transparencia: float = 0.0
    ior: float = 1.0


@dataclass
class DatosCilindro:
    """Datos geométricos y ópticos de un cilindro finito.

    Atributos:
        tipo: Identificador del tipo de objeto ("cilindro").
        centro: Coordenadas del punto medio del cilindro.
        radio: Radio de la sección circular (valor positivo).
        altura: Altura total del cilindro (valor positivo).
        eje: Vector unitario de orientación del eje del cilindro.
        color: Color RGB normalizado en el intervalo [0, 1].
        transparencia: Fracción de luz transmitida por refracción en [0, 1].
        ior: Índice de refracción del material (>= 1.0).
    """

    tipo: str
    centro: Vector3D
    radio: float
    altura: float
    eje: Vector3D
    color: Vector3D
    transparencia: float = 0.0
    ior: float = 1.0

ObjetoEscena = Union[
    DatosEsfera,
    DatosPlano,
    DatosTriangulo,
    DatosCubo,
    DatosCilindro,
]


@dataclass
class Escena:
    """Representación completa y validada de una escena 3D.

    Atributos:
        imagen: Resolución de salida (ancho y alto).
        camara: Parámetros de la cámara.
        fondo: Color RGB de fondo cuando un rayo no intersecta objetos.
        luz_ambiental: Coeficiente de iluminación ambiental en [0, 1].
        luces: Lista con al menos una fuente de luz puntual.
        objetos: Lista de figuras geométricas (esferas, planos, triángulos, cubos, cilindros).
    """

    imagen: ConfigImagen
    camara: ConfigCamara
    fondo: Vector3D
    luz_ambiental: float
    luces: List[Luz]
    objetos: List[ObjetoEscena]


def _es_numero(valor) -> bool:
    """Verifica que el valor sea int o float, excluyendo booleanos."""
    return isinstance(valor, (int, float)) and not isinstance(valor, bool)


def _es_entero_positivo(valor) -> bool:
    """Verifica que el valor sea un entero estrictamente mayor que cero."""
    return isinstance(valor, int) and not isinstance(valor, bool) and valor > 0


def _validar_vector3d(valor, nombre_campo: str) -> Vector3D:
    """Valida una lista de 3 números [x, y, z] y la convierte en Vector3D.

    Args:
        valor: Dato crudo leído del JSON.
        nombre_campo: Nombre descriptivo del campo para mensajes de error.

    Returns:
        Instancia de Vector3D con las tres componentes.

    Raises:
        SceneError: Si el valor no es una lista de exactamente 3 números.
    """
    if not isinstance(valor, list) or len(valor) != 3:
        raise SceneError(
            f"El campo '{nombre_campo}' debe ser una lista de 3 números [x, y, z]."
        )
    if not all(_es_numero(c) for c in valor):
        raise SceneError(f"Todos los componentes de '{nombre_campo}' deben ser números.")
    return Vector3D(valor[0], valor[1], valor[2])


def _validar_color(valor, nombre_campo: str) -> Vector3D:
    """Valida un color RGB [r, g, b] con componentes dentro de [0, 1].

    Args:
        valor: Dato crudo leído del JSON.
        nombre_campo: Nombre descriptivo del campo para mensajes de error.

    Returns:
        Instancia de Vector3D que representa el color RGB.

    Raises:
        SceneError: Si el formato es inválido o algún canal sale de [0, 1].
    """
    color = _validar_vector3d(valor, nombre_campo)
    for comp in (color.x, color.y, color.z):
        if comp < 0.0 or comp > 1.0:
            raise SceneError(
                f"El color en '{nombre_campo}' debe tener valores en el intervalo [0, 1]."
            )
    return color


def _obtener_campo(diccionario: dict, clave: str, contexto: str):
    """Extrae una clave obligatoria de un diccionario JSON.

    Args:
        diccionario: Objeto JSON donde buscar la clave.
        clave: Nombre del campo obligatorio.
        contexto: Ubicación en el JSON para reportar errores claros.

    Returns:
        Valor asociado a la clave.

    Raises:
        SceneError: Si la clave no está presente en el diccionario.
    """
    if clave not in diccionario:
        raise SceneError(f"Falta el campo obligatorio '{clave}' en {contexto}.")
    return diccionario[clave]


def _parsear_imagen(datos: dict) -> ConfigImagen:
    """Valida y construye la configuración de resolución de la imagen."""
    if not isinstance(datos, dict):
        raise SceneError("El campo 'imagen' debe ser un objeto JSON.")
    ancho = _obtener_campo(datos, "ancho", "imagen")
    alto = _obtener_campo(datos, "alto", "imagen")
    if not _es_entero_positivo(ancho) or not _es_entero_positivo(alto):
        raise SceneError("'imagen.ancho' e 'imagen.alto' deben ser enteros positivos.")
    return ConfigImagen(ancho=ancho, alto=alto)


def _parsear_camara(datos: dict) -> ConfigCamara:
    """Valida y construye la configuración de la cámara virtual."""
    if not isinstance(datos, dict):
        raise SceneError("El campo 'camara' debe ser un objeto JSON.")
    posicion = _validar_vector3d(
        _obtener_campo(datos, "posicion", "camara"), "camara.posicion"
    )
    mira_a = _validar_vector3d(
        _obtener_campo(datos, "mira_a", "camara"), "camara.mira_a"
    )
    fov = _obtener_campo(datos, "fov", "camara")
    if not _es_numero(fov) or fov <= 0 or fov >= 180:
        raise SceneError("'camara.fov' debe ser un número en el rango (0, 180) grados.")
    if posicion == mira_a:
        raise SceneError("'camara.posicion' y 'camara.mira_a' no pueden ser el mismo punto.")
    return ConfigCamara(posicion=posicion, mira_a=mira_a, fov=float(fov))


def _parsear_luces(datos) -> List[Luz]:
    """Valida y construye la lista de fuentes de luz puntuales."""
    if not isinstance(datos, list) or len(datos) == 0:
        raise SceneError("El campo 'luces' debe ser una lista con al menos una luz puntual.")
    luces = []
    for i, item in enumerate(datos):
        ctx = f"luces[{i}]"
        if not isinstance(item, dict):
            raise SceneError(f"Cada elemento en 'luces' debe ser un objeto JSON ({ctx}).")
        posicion = _validar_vector3d(
            _obtener_campo(item, "posicion", ctx), f"{ctx}.posicion"
        )
        intensidad = _obtener_campo(item, "intensidad", ctx)
        if not _es_numero(intensidad) or intensidad < 0:
            raise SceneError(f"'{ctx}.intensidad' debe ser un número mayor o igual a 0.")
        luces.append(Luz(posicion=posicion, intensidad=float(intensidad)))
    return luces


def _parsear_objetos(datos) -> List[ObjetoEscena]:
    """Valida y construye la lista de objetos geométricos soportados en la escena."""
    if not isinstance(datos, list):
        raise SceneError("El campo 'objetos' debe ser una lista.")
    objetos: List[ObjetoEscena] = []
    for i, item in enumerate(datos):
        ctx = f"objetos[{i}]"
        if not isinstance(item, dict):
            raise SceneError(f"Cada elemento en 'objetos' debe ser un objeto JSON ({ctx}).")
        tipo = _obtener_campo(item, "tipo", ctx)
        color = _validar_color(_obtener_campo(item, "color", ctx), f"{ctx}.color")

        # Propiedades ópticas opcionales para refracción (Ley de Snell)
        transparencia = item.get("transparencia", 0.0)
        if not _es_numero(transparencia) or transparencia < 0.0 or transparencia > 1.0:
            raise SceneError(f"'{ctx}.transparencia' debe ser un número en [0, 1].")

        ior = item.get("ior", 1.0)
        if not _es_numero(ior) or ior < 1.0:
            raise SceneError(f"'{ctx}.ior' debe ser un número mayor o igual a 1.0.")

        if tipo == "esfera":
            centro = _validar_vector3d(
                _obtener_campo(item, "centro", ctx), f"{ctx}.centro"
            )
            radio = _obtener_campo(item, "radio", ctx)
            if not _es_numero(radio) or radio <= 0:
                raise SceneError(f"'{ctx}.radio' debe ser un número mayor a 0.")
            objetos.append(
                DatosEsfera(tipo="esfera", centro=centro, radio=float(radio), color=color, transparencia=float(transparencia), ior=float(ior)
                )
            )
        elif tipo == "plano":
            punto = _validar_vector3d(
                _obtener_campo(item, "punto", ctx), f"{ctx}.punto"
            )
            normal = _validar_vector3d(
                _obtener_campo(item, "normal", ctx), f"{ctx}.normal"
            )
            if normal.norm() == 0:
                raise SceneError(f"'{ctx}.normal' no puede ser el vector cero.")
            # Se normaliza el vector normal para garantizar cálculos consistentes
            objetos.append(
                DatosPlano(
                    tipo="plano", punto=punto, normal=normal.normalize(), color=color, transparencia=float(transparencia), ior=float(ior)
                )
            )
        elif tipo == "triangulo":
            v0 = _validar_vector3d(_obtener_campo(item, "v0", ctx), f"{ctx}.v0")
            v1 = _validar_vector3d(_obtener_campo(item, "v1", ctx), f"{ctx}.v1")
            v2 = _validar_vector3d(_obtener_campo(item, "v2", ctx), f"{ctx}.v2")
            # Se verifica mediante producto cruz que los tres vértices no sean colineales
            if (v1 - v0).cross(v2 - v0).norm() == 0:
                raise SceneError(
                    f"Los vértices en '{ctx}' son colineales y no forman un triángulo válido."
                )
            objetos.append(
                DatosTriangulo(tipo="triangulo", v0=v0, v1=v1, v2=v2, color=color, transparencia=float(transparencia), ior=float(ior)
                )
            )
        elif tipo == "cubo":
            centro = _validar_vector3d(
                _obtener_campo(item, "centro", ctx), f"{ctx}.centro"
            )
            tamano_raw = _obtener_campo(item, "tamano", ctx)
            # Admite tanto un escalar uniforme como un vector de dimensiones [dx, dy, dz]
            if _es_numero(tamano_raw):
                if tamano_raw <= 0:
                    raise SceneError(f"'{ctx}.tamano' debe ser mayor a 0.")
                tamano: Union[float, Vector3D] = float(tamano_raw)
            else:
                tamano = _validar_vector3d(tamano_raw, f"{ctx}.tamano")
                if tamano.x <= 0 or tamano.y <= 0 or tamano.z <= 0:
                    raise SceneError(
                        f"Todas las dimensiones de '{ctx}.tamano' deben ser mayores a 0."
                    )
            objetos.append(
                DatosCubo(tipo="cubo", centro=centro, tamano=tamano, color=color, transparencia=float(transparencia), ior=float(ior)
                )
            )
        elif tipo == "cilindro":
            centro = _validar_vector3d(
                _obtener_campo(item, "centro", ctx), f"{ctx}.centro"
            )
            radio = _obtener_campo(item, "radio", ctx)
            if not _es_numero(radio) or radio <= 0:
                raise SceneError(f"'{ctx}.radio' debe ser un número mayor a 0.")
            altura = _obtener_campo(item, "altura", ctx)
            if not _es_numero(altura) or altura <= 0:
                raise SceneError(f"'{ctx}.altura' debe ser un número mayor a 0.")
            # Si no se especifica un eje en el JSON, se asume alineado con el eje vertical Y
            if "eje" in item:
                eje = _validar_vector3d(item["eje"], f"{ctx}.eje")
                if eje.norm() == 0:
                    raise SceneError(f"'{ctx}.eje' no puede ser el vector cero.")
                eje = eje.normalize()
            else:
                eje = Vector3D(0.0, 1.0, 0.0)
            objetos.append(
                DatosCilindro(tipo="cilindro", centro=centro, radio=float(radio), altura=float(altura), eje=eje, color=color, transparencia=float(transparencia), ior=float(ior)
                )
            )
        else:
            raise SceneError(
                f"Tipo de objeto no soportado en '{ctx}': '{tipo}'. "
                "Use 'esfera', 'plano', 'triangulo', 'cubo' o 'cilindro'."
            )
    return objetos


def cargar_escena(ruta_archivo: Union[str, Path]) -> Escena:
    """Lee, valida y parsea un archivo de escena JSON.

    Args:
        ruta_archivo: Ruta al archivo JSON de entrada.

    Returns:
        Instancia de Escena con todos los campos validados y convertidos.

    Raises:
        SceneError: Si el archivo no existe, no puede leerse, contiene JSON
            mal formado o incumple alguna regla de validación del esquema.
    """
    ruta = Path(ruta_archivo)
    if not ruta.exists():
        raise SceneError(f"No se encontró el archivo de escena: '{ruta}'.")
    if not ruta.is_file():
        raise SceneError(f"La ruta especificada no es un archivo válido: '{ruta}'.")

    try:
        with ruta.open("r", encoding="utf-8") as archivo:
            datos = json.load(archivo)
    except json.JSONDecodeError as exc:
        raise SceneError(
            f"El archivo '{ruta}' no es un JSON válido "
            f"(línea {exc.lineno}, columna {exc.colno}): {exc.msg}."
        ) from exc
    except OSError as exc:
        raise SceneError(f"No se pudo leer el archivo '{ruta}': {exc}.") from exc

    if not isinstance(datos, dict):
        raise SceneError("La raíz del archivo de escena debe ser un objeto JSON.")

    imagen = _parsear_imagen(_obtener_campo(datos, "imagen", "la raíz del JSON"))
    camara = _parsear_camara(_obtener_campo(datos, "camara", "la raíz del JSON"))
    fondo = _validar_color(_obtener_campo(datos, "fondo", "la raíz del JSON"), "fondo")

    luz_ambiental = _obtener_campo(datos, "luz_ambiental", "la raíz del JSON")
    if not _es_numero(luz_ambiental) or luz_ambiental < 0 or luz_ambiental > 1:
        raise SceneError("'luz_ambiental' debe ser un número en el intervalo [0, 1].")

    luces = _parsear_luces(_obtener_campo(datos, "luces", "la raíz del JSON"))
    objetos = _parsear_objetos(_obtener_campo(datos, "objetos", "la raíz del JSON"))

    return Escena(
        imagen=imagen,
        camara=camara,
        fondo=fondo,
        luz_ambiental=float(luz_ambiental),
        luces=luces,
        objetos=objetos,
    )