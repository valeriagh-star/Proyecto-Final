"""Pruebas unitarias para el lector de escenas (src/scene.py) y la CLI (raytracer.py).

Verifica la carga correcta de escenas válidas, la detección de archivos
inexistentes o mal formados, las validaciones de esquema/rangos y la
ejecución limpia de la interfaz de línea de comandos.
"""

import json
import pytest

from raytracer import main
from src.scene import DatosEsfera, DatosPlano, DatosCilindro, DatosCubo, DatosTriangulo, SceneError, cargar_escena
from src.vector import Vector3D


# Escena base tomada del formato oficial de la especificación del proyecto
ESCENA_VALIDA = {
    "imagen": {"ancho": 400, "alto": 225},
    "camara": {"posicion": [0, 1, 3], "mira_a": [0, 0, -3], "fov": 60},
    "fondo": [0.6, 0.8, 1.0],
    "luz_ambiental": 0.1,
    "luces": [{"posicion": [5, 5, 0], "intensidad": 1.0}],
    "objetos": [
        {"tipo": "esfera", "centro": [0, 0, -3], "radio": 1, "color": [0.9, 0.3, 0.2]},
        {"tipo": "plano", "punto": [0, -1, 0], "normal": [0, 1, 0], "color": [0.8, 0.8, 0.8]},
    ],
}


def test_cargar_escena_valida(tmp_path):
    """Comprueba que una escena JSON válida se parsea correctamente a objetos tipados."""
    archivo = tmp_path / "escena.json"
    archivo.write_text(json.dumps(ESCENA_VALIDA), encoding="utf-8")

    escena = cargar_escena(archivo)

    # Verifica dimensiones de imagen, cámara, fondo, luz ambiental y luces
    assert escena.imagen.ancho == 400
    assert escena.imagen.alto == 225
    assert escena.camara.posicion == Vector3D(0, 1, 3)
    assert escena.camara.mira_a == Vector3D(0, 0, -3)
    assert escena.camara.fov == 60.0
    assert escena.fondo == Vector3D(0.6, 0.8, 1.0)
    assert escena.luz_ambiental == 0.1
    assert len(escena.luces) == 1
    assert escena.luces[0].posicion == Vector3D(5, 5, 0)
    assert escena.luces[0].intensidad == 1.0
    
    # Verifica que los objetos se hayan parseado correctamente a sus clases específicas
    assert len(escena.objetos) == 2
    assert isinstance(escena.objetos[0], DatosEsfera)
    assert escena.objetos[0].centro == Vector3D(0, 0, -3)
    assert escena.objetos[0].radio == 1.0
    assert isinstance(escena.objetos[1], DatosPlano)
    assert escena.objetos[1].normal == Vector3D(0, 1, 0)


def test_archivo_inexistente():
    """Verifica que intentar cargar un archivo inexistente lance SceneError."""
    with pytest.raises(SceneError, match="No se encontró el archivo"):
        cargar_escena("no_existe_esta_escena.json")


def test_json_mal_formado(tmp_path):
    """Verifica que un archivo con sintaxis JSON inválida lance SceneError."""
    archivo = tmp_path / "rota.json"
    archivo.write_text('{"imagen": {"ancho": 400, }', encoding="utf-8")

    with pytest.raises(SceneError, match="no es un JSON válido"):
        cargar_escena(archivo)


def test_falta_campo_obligatorio(tmp_path):
    """Verifica que la ausencia de un campo obligatorio ('camara') lance SceneError."""
    datos = dict(ESCENA_VALIDA)
    del datos["camara"]
    archivo = tmp_path / "sin_camara.json"
    archivo.write_text(json.dumps(datos), encoding="utf-8")

    with pytest.raises(SceneError, match="camara"):
        cargar_escena(archivo)


def test_color_fuera_de_rango(tmp_path):
    """Verifica que se rechacen colores con canales fuera del intervalo [0,1]."""
    datos = json.loads(json.dumps(ESCENA_VALIDA))
    datos["fondo"] = [1.5, 0.0, 0.0]
    archivo = tmp_path / "color_malo.json"
    archivo.write_text(json.dumps(datos), encoding="utf-8")

    with pytest.raises(SceneError, match=r"\[0, 1\]"):
        cargar_escena(archivo)


def test_radio_invalido(tmp_path):
    """Verifica que una esfera con radio negativo o nulo sea rechazada."""
    datos = json.loads(json.dumps(ESCENA_VALIDA))
    datos["objetos"][0]["radio"] = -2
    archivo = tmp_path / "radio_negativo.json"
    archivo.write_text(json.dumps(datos), encoding="utf-8")

    with pytest.raises(SceneError, match="radio"):
        cargar_escena(archivo)


def test_tipo_objeto_desconocido(tmp_path):
    """Verifica que un tipo de objeto no soportado lance SceneError."""
    datos = json.loads(json.dumps(ESCENA_VALIDA))
    datos["objetos"].append({"tipo": "piramide", "color": [1, 1, 1]})
    archivo = tmp_path / "tipo_malo.json"
    archivo.write_text(json.dumps(datos), encoding="utf-8")

    with pytest.raises(SceneError, match="Tipo de objeto no soportado"):
        cargar_escena(archivo)


def test_cli_escena_valida(tmp_path):
    """Comprueba que la CLI retorne código 0 al recibir una escena válida."""
    archivo = tmp_path / "escena.json"
    archivo.write_text(json.dumps(ESCENA_VALIDA), encoding="utf-8")

    codigo = main([str(archivo), str(tmp_path / "salida.ppm"), "--trabajadores", "4"])
    assert codigo == 0


def test_cli_archivo_inexistente_no_lanza_excepcion(capsys):
    """Comprueba que la CLI maneje archivos faltantes por stderr y retorne código 1."""
    codigo = main(["no_existe.json", "salida.ppm", "--trabajadores", "2"])
    captura = capsys.readouterr()

    assert codigo == 1
    assert "Error al cargar la escena" in captura.err

def test_cargar_nuevas_figuras_y_refraccion(tmp_path):
    """Verifica el parseo de triángulo, cubo, cilindro y parámetros de refracción."""
    datos = json.loads(json.dumps(ESCENA_VALIDA))
    datos["objetos"] = [
        {
            "tipo": "triangulo",
            "v0": [-1, 0, -2],
            "v1": [1, 0, -2],
            "v2": [0, 2, -2],
            "color": [0.9, 0.7, 0.1],
        },
        {
            "tipo": "cubo",
            "centro": [2, 0.5, -2],
            "tamano": [1.0, 2.0, 1.5],
            "color": [0.2, 0.8, 0.3],
        },
        {
            "tipo": "cilindro",
            "centro": [-2, 1, -2],
            "radio": 0.5,
            "altura": 2.0,
            "color": [0.2, 0.4, 0.9],
        },
        {
            "tipo": "esfera",
            "centro": [0, 0, 0],
            "radio": 0.8,
            "color": [1.0, 1.0, 1.0],
            "transparencia": 0.85,
            "ior": 1.5,
        },
    ]
    archivo = tmp_path / "escena_extras.json"
    archivo.write_text(json.dumps(datos), encoding="utf-8")

    escena = cargar_escena(archivo)

    # Verifica triángulo y coordenadas de sus vértices
    assert isinstance(escena.objetos[0], DatosTriangulo)
    assert escena.objetos[0].v2 == Vector3D(0, 2, -2)

    # Verifica cubo con dimensiones vectoriales [dx, dy, dz]
    assert isinstance(escena.objetos[1], DatosCubo)
    assert escena.objetos[1].tamano == Vector3D(1.0, 2.0, 1.5)

    # Verifica cilindro y su eje vertical por defecto
    assert isinstance(escena.objetos[2], DatosCilindro)
    assert escena.objetos[2].eje == Vector3D(0.0, 1.0, 0.0)

    # Verifica esfera con transparencia e índice de refracción
    assert isinstance(escena.objetos[3], DatosEsfera)
    assert escena.objetos[3].transparencia == 0.85
    assert escena.objetos[3].ior == 1.5


def test_triangulo_colineal_invalido(tmp_path):
    """Verifica que tres vértices alineados en la misma recta lancen SceneError."""
    datos = json.loads(json.dumps(ESCENA_VALIDA))
    datos["objetos"] = [
        {
            "tipo": "triangulo",
            "v0": [0, 0, 0],
            "v1": [1, 1, 1],
            "v2": [2, 2, 2],
            "color": [1, 0, 0],
        }
    ]
    archivo = tmp_path / "triangulo_malo.json"
    archivo.write_text(json.dumps(datos), encoding="utf-8")

    with pytest.raises(SceneError, match="colineales"):
        cargar_escena(archivo)


def test_parametros_refraccion_invalidos(tmp_path):
    """Verifica el rechazo de transparencia fuera de [0,1] e IOR menor a 1.0."""
    datos = json.loads(json.dumps(ESCENA_VALIDA))
    # Caso 1: transparencia mayor a 1.0
    datos["objetos"][0]["transparencia"] = 1.5
    archivo = tmp_path / "transp_mala.json"
    archivo.write_text(json.dumps(datos), encoding="utf-8")

    with pytest.raises(SceneError, match="transparencia"):
        cargar_escena(archivo)

    # Caso 2: índice de refracción menor a 1.0
    datos["objetos"][0]["transparencia"] = 0.5
    datos["objetos"][0]["ior"] = 0.8
    archivo.write_text(json.dumps(datos), encoding="utf-8")

    with pytest.raises(SceneError, match="ior"):
        cargar_escena(archivo)