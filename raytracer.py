import argparse
import sys
from typing import Optional, Sequence

from src.scene import SceneError, cargar_escena
from src.renderer import renderizar


def _entero_positivo(valor: str) -> int:
    """
    Valida que el número de trabajadores recibido sea un entero positivo.

    Primero intenta convertir el valor de texto a un número entero.
    Si la conversión falla, genera un error de tipo de argumento.
    También verifica que el número sea mayor o igual a 1.
    """
    try:
        # Convertimos el valor recibido, que es una cadena de texto, a entero.
        numero = int(valor)
    except ValueError as exc:
        # Si el valor no representa un entero, mostramos un mensaje de error.
        raise argparse.ArgumentTypeError(
            f"El número de trabajadores debe ser un entero positivo, se recibió '{valor}'."
        ) from exc

    # Comprobamos que el número de trabajadores sea al menos 1.
    if numero < 1:
        raise argparse.ArgumentTypeError(
            "El número de trabajadores debe ser mayor o igual a 1."
        )

    # Si pasó las validaciones, devolvemos el número entero.
    return numero


def construir_parser() -> argparse.ArgumentParser:
    """
    Construye el analizador de argumentos de la línea de comandos.

    Define los argumentos que necesita el programa para ejecutarse:
    el archivo de escena, la ruta de salida y el número de trabajadores.
    """
    # Creamos el parser, que permite interpretar los argumentos recibidos.
    parser = argparse.ArgumentParser(
        prog="raytracer.py",
        description=(
            "Ray tracer en Python 3 estándar que genera imágenes "
            "PPM a partir de una escena JSON."
        ),
    )

    # Primer argumento obligatorio: ruta del archivo JSON de la escena.
    parser.add_argument(
        "escena",
        help="Ruta al archivo JSON con la descripción de la escena.",
    )

    # Segundo argumento obligatorio: ruta donde se guardará la imagen PPM.
    parser.add_argument(
        "salida",
        help="Ruta del archivo de imagen de salida en formato PPM.",
    )

    # Argumento opcional para indicar cuántos procesos trabajadores se utilizarán.
    # Si el usuario no especifica este argumento, se utiliza 1.
    # La función _entero_positivo valida el valor antes de aceptarlo.
    parser.add_argument(
        "--trabajadores",
        type=_entero_positivo,
        default=1,
        help=(
            "Número de procesos trabajadores a usar "
            "(por defecto: 1, modo secuencial)."
        ),
    )

    # Devolvemos el parser ya configurado.
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    """
    Función principal del programa.

    Recibe los argumentos de ejecución, carga la escena, muestra
    información sobre ella y genera la imagen de salida.

    Devuelve 0 si la ejecución termina correctamente y 1 si ocurre un error.
    """
    # Construimos el parser y procesamos los argumentos recibidos.
    parser = construir_parser()
    args = parser.parse_args(argv)

    # Cargar y validar la escena JSON.
    try:
        # Leemos el archivo JSON y lo convertimos en una escena del proyecto.
        escena = cargar_escena(args.escena)

    except SceneError as exc:
        # Si la escena contiene errores o no puede validarse,
        # mostramos el mensaje en la salida de errores.
        print(
            f"Error al cargar la escena: {exc}",
            file=sys.stderr
        )

        # Indicamos que el programa terminó debido a un error.
        return 1

    # Mostramos información general de la escena que se cargó.
    # Incluye dimensiones, cantidad de objetos, luces y trabajadores.
    print(
        f"Escena cargada correctamente: "
        f"{escena.imagen.ancho}x{escena.imagen.alto}, "
        f"{len(escena.objetos)} objeto(s), "
        f"{len(escena.luces)} luz(ces), "
        f"{args.trabajadores} trabajador(es)."
    )

    # Generar la imagen utilizando el renderer secuencial.
    try:
        # Llamamos al módulo renderer para calcular los píxeles
        # y guardar la imagen en la ruta indicada por el usuario.
        renderizar(escena, args.salida)

    except (OSError, ValueError) as exc:
        # OSError puede ocurrir si hay problemas al crear o escribir
        # el archivo. ValueError puede indicar datos no válidos.
        print(
            f"Error al generar la imagen: {exc}",
            file=sys.stderr
        )

        # Indicamos que la generación de la imagen falló.
        return 1

    # Si no ocurrió ningún error, confirmamos que la imagen se generó.
    print(f"Imagen generada correctamente: {args.salida}")

    # Indicamos que el programa terminó correctamente.
    return 0


# Esta condición comprueba si el archivo se está ejecutando directamente.
# Si es así, inicia el programa llamando a main().
if __name__ == "__main__":
    # sys.exit utiliza el valor devuelto por main como código de salida.
    sys.exit(main())
