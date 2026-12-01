"""Punto de entrada por línea de comandos (CLI) para el Ray Tracer.

Uso:
    python raytracer.py escena.json salida.ppm --trabajadores 4

Valida los argumentos de entrada, carga la escena desde el archivo JSON
mediante src.scene y maneja cualquier error de formato o de archivo de
forma controlada sin mostrar excepciones no capturadas.
"""

import argparse
import sys
from typing import Optional, Sequence

from src.scene import SceneError, cargar_escena


def _entero_positivo(valor: str) -> int:
    """Validador de argparse para exigir un entero mayor o igual a 1.

    Args:
        valor: Cadena recibida desde la línea de comandos.

    Returns:
        Número entero positivo convertido.

    Raises:
        argparse.ArgumentTypeError: Si el valor no es un entero >= 1.
    """
    try:
        numero = int(valor)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            f"El número de trabajadores debe ser un entero positivo, se recibió '{valor}'."
        ) from exc
    if numero < 1:
        raise argparse.ArgumentTypeError(
            "El número de trabajadores debe ser mayor o igual a 1."
        )
    return numero


def construir_parser() -> argparse.ArgumentParser:
    """Construye y configura el parser de argumentos de la CLI.

    Returns:
        Instancia de argparse.ArgumentParser con los argumentos requeridos:
        escena, salida y --trabajadores.
    """
    parser = argparse.ArgumentParser(
        prog="raytracer.py",
        description=(
            "Ray tracer en Python 3 estándar que genera imágenes PPM "
            "a partir de una escena JSON."
        ),
    )
    parser.add_argument(
        "escena",
        help="Ruta al archivo JSON con la descripción de la escena.",
    )
    parser.add_argument(
        "salida",
        help="Ruta del archivo de imagen de salida en formato PPM (ej. salida.ppm).",
    )
    parser.add_argument(
        "--trabajadores",
        type=_entero_positivo,
        default=1,
        help="Número de procesos trabajadores a usar (por defecto: 1, modo secuencial).",
    )
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    """Ejecuta el flujo principal de la CLI.

    Args:
        argv: Lista opcional de argumentos (útil para pruebas unitarias).
            Si es None, argparse lee directamente sys.argv[1:].

    Returns:
        Código de salida del proceso (0 si la carga fue exitosa, 1 si hubo error).
    """
    parser = construir_parser()
    args = parser.parse_args(argv)

    # Carga controlada para evitar tracebacks ante archivos inválidos o faltantes
    try:
        escena = cargar_escena(args.escena)
    except SceneError as exc:
        print(f"Error al cargar la escena: {exc}", file=sys.stderr)
        return 1

    print(
        f"Escena cargada correctamente: {escena.imagen.ancho}x{escena.imagen.alto}, "
        f"{len(escena.objetos)} objeto(s), {len(escena.luces)} luz(ces), "
        f"{args.trabajadores} trabajador(es)."
    )
    print(f"Archivo de salida configurado: {args.salida}")

    # Punto de integración para Ola 2 / Ola 3 (src/renderer.py):
    # from src.renderer import renderizar
    # renderizar(escena, args.salida, trabajadores=args.trabajadores)
    return 0


if __name__ == "__main__":
    sys.exit(main())