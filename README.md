# Proyecto Final

## RAY TRACER

> ### Integrantes del Equipo:
> * Flores Corona Astrid
> * Flores Leyva Ivone Alejandra
> * García Herrera Valeria
> * Grajeda Palacios Dulce Abril
> * Ortíz Trujillo Jimena
> * Pérez Megchun Pablo de Jesús

> ### Breve descripción del proyecto:
> <p align="justify">
> Un ray tracer es un programa que genera la imagen de una escena tridimensional. Por cada píxel de la imagen se lanza un rayo desde la cámara, se busca el primer objeto con el que choca y se calcula el color de ese punto de acuerdo con las luces de la escena. El objetivo de este proyecto es implementar un ray tracer que lea la descripción de una escena desde un archivo, genere su imagen y reparta el cálculo entre varios hilos o procesos.
> </p>

---

## Lenguaje y Requisitos
* **Lenguaje:** Python 3.10 o superior (lenguaje interpretado, no requiere compilación previa).
* **Dependencias:** Biblioteca estándar de Python (`math`, `json`, `argparse`, `multiprocessing`) y `pytest` para la ejecución de pruebas unitarias.

```bash
pip install pytest
```

## Estructura del proyecto
```text
Proyecto-Final/
├── src/                      # Módulos del programa (vector, ray, camera, geometry, material, scene, renderer)
├── tests/                    # Pruebas unitarias con pytest
├── scenes/                   # Escenas de prueba (.json), renders originales (.ppm), vistas previas (.png) y SCENES.md
├── ejemplos/                 # Escena básica de prueba rápida
├── raytracer.py              # Punto de entrada CLI
├── README.md                 # Documentación principal del proyecto
├── INFORME_RENDIMIENTO.md    # Benchmarks en Windows y verificación de integridad SHA-256
├── INFORME_RENDIMIENTO_2.md  # Benchmarks en Linux y análisis con Ley de Amdahl
└── DECLARACION_IA.md         # Registro de uso de herramientas de IA
```

## Ejecución del programa
El programa se ejecuta desde la línea de comandos pasando la ruta de la escena en formato .json, la ruta de salida en formato .ppm y, opcionalmente, el número de procesos trabajadores (--trabajadores):

```bash
python3 raytracer.py scenes/escena1_basica.json scenes/escena1_basica.ppm --trabajadores 4
python3 raytracer.py scenes/escena2_dos_luces.json scenes/escena2_dos_luces.ppm --trabajadores 4
python3 raytracer.py scenes/escena3_benchmark.json scenes/escena3_benchmark.ppm --trabajadores 4
python3 raytracer.py scenes/escena_extras.json scenes/escena_extras.ppm --trabajadores 4
```

Para consultar la descripción detallada de cada escena y sus parámetros, revisar scenes/SCENES.md.

## Conversión de salida `.ppm` a `.png`
El renderizador genera imágenes en formato de texto plano **PPM (`P3`)**. Para convertirlas a **PNG** desde la terminal, se puede utilizar el siguiente comando:

* **Con Python y Pillow:**

  ```bash
  python3 -c "from PIL import Image; Image.open('scenes/escena1_basica.ppm').save('scenes/escena1_basica.png')"
  python3 -c "from PIL import Image; Image.open('scenes/escena2_dos_luces.ppm').save('scenes/escena2_dos_luces.png')"
  python3 -c "from PIL import Image; Image.open('scenes/escena3_benchmark.ppm').save('scenes/escena3_benchmark.png')"
  python3 -c "from PIL import Image; Image.open('scenes/escena_extras.ppm').save('scenes/escena_extras.png')"  
  ```

## Ejecución de pruebas
Para correr toda la suite de pruebas unitarias (vectores, rayos, cámara, figuras geométricas, materiales, escenas, renderizador y paralelismo): `pytest -v`.

## Verificación de la CLI y manejo de errores
La interfaz de línea de comandos valida las entradas antes de iniciar el renderizado y captura excepciones **(SceneError y errores de archivo o argumentos)** para mostrar mensajes descriptivos sin interrupciones no controladas:

```bash
python3 raytracer.py archivo_inexistente.json salida.ppm --trabajadores 4
```

- **Salida esperada:**

```bash
Error al cargar la escena: No se encontró el archivo de escena: 'archivo_inexistente.json'.
```

## Extras implementados
Además de las figuras base (esfera y plano), la iluminación, las sombras, la reflexión y el renderizado paralelo, se implementaron los siguientes extras:

- **Nuevas figuras geométricas (`src/geometry.py`):**
  - **Triángulo:** Intersección rayo-triángulo mediante el algoritmo de Möller–Trumbore con cálculo de normal de cara.
  - **Cubo:** Caja alineada a los ejes (AABB) definida por su centro y tamaño de lado, con detección de cara impactada para el cálculo exacto de normales.
  - **Cilindro:** Cilindro finito alineado al eje $Y$ definido por centro, radio y altura, incluyendo intersección con el cuerpo lateral y ambas tapas circulares.
- **Refracción (`src/renderer.py` y `src/material.py`):**
  - Simulación de transmisión de luz a través de medios transparentes mediante la **Ley de Snell** (usando los atributos `ior` y `transparencia`), manejo de entrada/salida de medios y reflexión interna total.
- **Escena de validación de extras (`scenes/escena_extras.json`):**
  - Escena diseñada específicamente para probar en conjunto el cubo, el cilindro, el triángulo y una esfera refractiva.