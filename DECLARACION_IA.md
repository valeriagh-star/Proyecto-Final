# Declaración de uso de Inteligencia Artificial

**Actividad:** Proyecto Final (RAY TRACER)

**Integrantes:**
1. Flores Corona Astrid
2. Flores Leyva Ivone Alejandra
3. García Herrera Valeria
4. Grajeda Palacios Dulce Abril
5. Ortiz Trujillo Jimena
6. Pérez Megchun Pablo de Jesús

**Fecha:** 30 de noviembre de 2026
---

## 0. ¿Se usó IA en esta actividad?

- [ ] **No.** Firmen la última sección y terminen. Con eso queda completa.
- [ ✔ ] **Sí.** Contesten los cinco puntos.

---

## 1. Herramienta(s) utilizada(s)

| Herramienta | Versión o modelo, si lo saben |
|---|---|
| Google Gemini | Flash (asistencia en chat) |
| GitHub Copilot | Extensión autocompletado en Visual Studio Code |
| Chatgpt | ChatGPT-6 |
---

## 2. Objetivo del uso

| Para qué la usamos | En qué parte del entregable |
|---|---|
| Comprender las operaciones vectoriales en 3D (producto punto, producto cruz, normalización, reflexión y refracción) y los casos borde para las pruebas unitarias. | `src/vector.py` (clase `Vector3D`) y `tests/test_vector.py` |
| Entender qué representan el origen, la dirección y t en un rayo. | `src/ray.py` |
| Comprender cómo un punto y una normal describen la orientación de un plano. | `src/geometry.py`, clase `Plane` |
| Entender cómo el **producto punto** ayuda a reconocer si un rayo cruza una superficie o va paralelo. | `src/geometry.py`, intersecciones de `Sphere` y `Plane` |
| Comprender la ecuación matemática para hallar la intersección entre un rayo y una esfera. | `src/geometry.py`, clase `Sphere`|
| Entender qué comportamientos conviene comprobar en las pruebas de geometría. | `tests/test_geometry.py` |
| Resolver errores puntuales cuando se intentó usar **multiprocessing.Pool** para repartir las filas de la imagen (daba error al pasar los argumentos entre procesos) y para evitar abrir procesos extra cuando solo se usa **--trabajadores 1**. | `src/renderer.py` (_renderizar_fila, renderizar_escena) y `raytracer.py` |
| Acomodar bien los parámetros de luces y posiciones en los archivos JSON de prueba y benchmark para que las sombras y los objetos sí salieran en cuadro. | `scenes/escena1_basica.json`, `scenes/escena2_dos_luces.json`, `scenes/escena3_benchmark.json` y `scenes/SCENES.md` |
| Entender y resolver los conflictos de Git (`git merge`) cuando los demás compañeros subieron la clase `Camera` y `_hay_sombra`, para conectar mi paralelismo sin romper los tests que ya pasaban. | `src/renderer.py` y `raytracer.py` |
| Redistribuir las coordenadas y tamaños de las figuras en la escena de extras (cubo, cilindro, triángulo y esfera refractiva) para evitar que se taparan entre sí, y convertir los renders `.ppm` a `.png` para mostrarlos en la documentación. | `scenes/escena_extras.json`, `scenes/*.png`, `README.md` y `scenes/SCENES.md` |
| Guiar la estrategia de integración de ramas en GitHub (rama temporal de prueba antes de `main`, resolución de revisiones requeridas en **Pull Requests** y actualización de `feature/extras` con `origin/main`). | Flujo de control de versiones y Pull Requests del repositorio |
| Diseño, implementación y documentación del lector de escenas JSON, la interfaz de línea de comandos (CLI), pruebas unitarias con pytest y guía paso a paso para el flujo de Git/GitHub. | `src/scene.py`, `raytracer.py` y `tests/test_scene.py` (rama feature/scene-cli) |
| Comprender el funcionamiento de la iluminación ambiental y difusa mediante el modelo de Lambert y recibir apoyo durante el desarrollo de su implementación. | `src/material.py` |
| Revisar, explicar y documentar el código, así como describir el funcionamiento de las pruebas unitarias. | `src/material.py` y `tests/test_material.py` |

---

## 3. Prompts principales

```
(prompt 1)
Ayúdame a entender las operaciones principales que necesita la clase Vector3D para un ray tracer (producto punto, producto cruz, normalización, reflexión y refracción con la ley de Snell) y qué casos borde conviene probar en tests/test_vector.py(como vector cero al normalizar o reflexión interna total).
```

```
(prompt 2)
Estoy armando mis escenas en JSON para probar las luces y el rendimiento del paralelismo, pero una esfera me sale fuera de cuadro y las sombras casi no se notan. ¿Qué valores de posición de cámara y luces me recomiendas ajustar para que se aprecie bien el efecto?
```

```
(prompt 3)
Hice merge de la rama feature/renderer-ppm a la mía y me salieron conflictos en src/renderer.py y raytracer.py porque ya agregaron Camera y _hay_sombra. ¿Cómo conecto Camera.generate_ray y _hay_sombra dentro de mi función _renderizar_fila sin echar a perder los tests de pytest?
```

```
(prompt 4)
Explícame cómo se representa un rayo en 3D y qué significa el parámetro t en la fórmula del punto sobre el rayo.
```

```
(prompt 5)
¿Cómo se usan el punto y la normal para describir un plano, y cómo puedo visualizar si un rayo lo cruza o va paralelo?
```

```
(prompt 6)
Ayúdame a entender cómo el producto punto sirve para detectar intersecciones entre rayos y superficies. Usa un ejemplo sencillo, sin escribir código.
```

```
(prompt 7)
Guíame para calcular la intersección entre un rayo y una esfera. Quiero entender la ecuación antes de escribir Sphere.intersect().
```

```
(prompt 8)
Explícame qué comportamientos conviene verificar en las pruebas de geometría para asegurar que esfera y plano manejan bien los impactos, los casos sin intersección y sus normales. No escribas código ni me des pruebas listas; solo ayúdame a entender qué debería comprobar.
```

```
(prompt 9)
En scenes/escena_extras.json el cubo, el cilindro, el triángulo y la esfera refractiva se traslapan o salen cortados al renderizar. Cómo puedo ajustar sus coordenadas y la posición de la cámara para que las cuatro figuras se aprecien completas y separadas en el encuadre?
```

```
(prompt 10)
Cómo convierto localmente las imágenes .ppm generadas por el raytracer a formato .png?
```

```
(prompt 11)
Quiero probar localmente cómo quedan unidas todas las ramas de mi equipo antes de fusionarlas en main mediante Pull Requests, sin ensuciar mi rama feature/extras. Qué comandos de Git uso para crear una rama de prueba, verificar los tests y luego traer los cambios de origin/main?
```

```
(prompt 12)
Quiero que me ayudes con Git y GitHub para mi proyecto final de Modelado y Programación. Es un Ray Tracer desarrollado por un equipo de 6 personas, donde cada integrante trabaja en una rama diferente. Al principio, el repositorio solo tenía la estructura del proyecto y algunos archivos vacíos; varias ramas todavía no tenían avances. Necesito ayuda para manejar las ramas, revisar cambios, hacer commits, subir y descargar actualizaciones, comparar ramas, resolver conflictos e integrar el trabajo de todos sin perder nada. Dame un solo comando de PowerShell a la vez, explícame qué hace y espera a que te comparta el resultado antes de continuar. Soy principiante con Git, así que guíame paso a paso. Solo quiero ayuda con Git y GitHub, no con la programación del proyecto.
```

```
(prompt 13)
Ya tengo el render por filas y el argumento --trabajadores en raytracer.py, pero cuando meto multiprocessing.Pool.map me marca error porque la función recibe varios argumentos. ¿Cómo le hago para pasarle la fila y la escena sin que falle?
```

```
(prompt 14)
Te paso las especificaciones del proyecto (el PDF oficial y la distribución de ramas) junto con el archivo src/vector.py ya existente; apóyame para estructurar e implementar el parser de JSON (src/scene.py), la CLI (raytracer.py) y las pruebas unitarias (tests/test_scene.py) usando únicamente la biblioteca estándar de Python 3.
```

```
(prompt 15)
Después de revisar el código y probarlo, ayúdame a documentar los tres archivos (src/scene.py, raytracer.py y tests/test_scene.py) con docstrings claros (módulos, clases, funciones, argumentos y excepciones) y guíame para subir los cambios y abrir el Pull Request en GitHub.
```

```
(prompt 16)
Ayúdame a comprender cómo funciona la iluminación ambiental y difusa mediante el modelo de Lambert y cómo implementarla en Python.
```

```
(prompt 17)
Explícame cómo se calcula la contribución de cada fuente de luz utilizando el producto punto entre la normal de la superficie y la dirección de la luz.
```

```
(prompt 18)
Ayúdame a revisar y documentar mi código de iluminación, explicando sus métodos, parámetros y funcionamiento sin modificar su lógica.
```

```
(prompt 19)
Explícame qué comprueba cada una de mis pruebas unitarias de iluminación.
```
---

## 4. Cómo se incorporó o se descartó lo obtenido

**Éste es el punto que más pesa.**

| Qué produjo la herramienta | ¿Aceptado, modificado o descartado? | Por qué | Dónde quedó (archivo / commit) |
|---|---|---|---|
| Idea de juntar (y, escena) en una sola tupla para _renderizar_fila y usar Pool.map. | Modificado | Lo adapté a nuestra clase Escena y le dejé un `if trabajadores == 1:` para que cuando corra secuencial no pierda tiempo creando procesos innecesarios. | `src/renderer.py` (renderizar_escena, _renderizar_fila) |
| Una función temporal para calcular los rayos de cámara dentro de `src/renderer.py` mientras mis compañeros terminaban `camera.py`. | Descartado | En cuanto subieron `src/camera.py`, borré esa función provisional y conecté directamente `Camera.generate_ray(x, y)` y `_hay_sombra`. | `src/renderer.py` **(commit b10b0b0)** |
| Ajustes en coordenadas de luces/cámara para los JSON de prueba y comentarios explicativos en el código. | Modificado | Probé los valores en las escenas hasta que se vieran bien las sombras y dejé los comentarios solo en `src/renderer.py` y `raytracer.py` sin tocar `src/camera.py` para respetar el archivo de mi compañera. | `scenes/*.json`, `src/renderer.py`, `raytracer.py` |
| Explicación de la fórmula **P(t) = O + tD** y del significado de **t**. | Aceptado | Ayudó a entender cómo se obtienen puntos sobre el rayo. | Concepto para `src/ray.py`; **(commit 6fefbf4)** |
| Explicación de cómo el punto y la normal describen el plano. | Aceptado | Aclaró la orientación del plano y el papel de la normal. | Concepto para `Plane` en `src/geometry.py`; **(commit 27fd980)** |
| Explicación del producto punto para detectar paralelismo y cruces. | Aceptado | Sirvió para comprender el cálculo de intersección. | `src/geometry.py`, clases `Sphere` y `Plane`; **(commits 84351c4 y 27fd980)** | 
| Explicación de la ecuación de intersección entre un rayo y una esfera. | Aceptado | Ayudó a comprender de dónde salen los coeficientes y las soluciones t. | `src/geometry.py`, clase `Sphere`; **(commit 84351c4)** |
| Orientación sobre comportamientos que conviene verificar: impacto, ausencia de impacto, plano paralelo y normales. | Aceptado | Ayudó a entender el propósito de las pruebas. | `tests/test_geometry.py`; **(commit a2f5ab1) |
| Propuesta de coordenadas espaciales para separar las 4 figuras de `escena_extras.json` y estructura de tabla Markdown con vistas previas `.png`. | Modificado | Se ajustaron manualmente los radios, vértices del triángulo y posición de luces tras renderizar varias pruebas hasta lograr que la refracción de la esfera y las sombras de cada figura quedaran nítidas y sin oclusión. | `scenes/escena_extras.json`, `scenes/*.png`, `README.md` y `scenes/SCENES.md` (rama `feature/extras`) |
| Comandos de Git para crear una rama temporal `prueba-integracion`, fusionar las ramas remotas del equipo y sincronizar `origin/main` tras el primer Pull Request. | Aceptado | Permitió comprobar localmente que las 75 pruebas unitarias pasaban juntas antes de integrar las ramas en `main`. | Flujo de integración en ramas `feature/extras` y `main`|
| Comandos e instrucciones para revisar el estado del repositorio y conocer las ramas existentes. | Aceptado| Nos ayudaron a identificar en qué rama estábamos y qué cambios había pendientes.| Repositorio de GitHub.|
| Instrucciones para cambiar de rama, descargar actualizaciones y subir cambios.| Modificado | Se utilizaron de acuerdo con el estado real del repositorio y las necesidades del equipo.| Ramas de trabajo del proyecto.|
| Explicación de operaciones vectoriales en 3D (`dot`, `cross`, `normalize`, `reflect`, `refract`) y validación de casos borde (vector nulo y reflexión interna total). | Modificado | Se implementó la clase `Vector3D` con operadores sobrecargados (`+`, `-`, `*`), ajustando las tolerancias numéricas para `pytest` y cubriendo todos los casos en `tests/test_vector.py`. | `src/vector.py` y `tests/test_vector.py` |
| Estructura del parser JSON, manejo de errores con `SceneError`, argumentos de `argparse` en la CLI, docstrings y batería de pruebas unitarias. | Modificado | Se adaptaron las validaciones de claves/tipos del JSON y los mensajes de error en español para cumplir exactamente con el PDF oficial, verificando cada caso en `pytest`. | `src/scene.py`, `raytracer.py` y `tests/test_scene.py` |
| Implementación del parser de escenas JSON y validación de esquema/rangos. | Modificado | Se adaptó para usar la clase `Vector3D` real de `src/vector.py` (en lugar de `Vec3` como decía el borrador inicial) y se corrigió un error de sintaxis al copiar una cadena en `src/scene.py`. | `src/scene.py` **(commit 4bf1cef)** |
| Configuración de la CLI con `argparse` y manejo controlado de errores (`SceneError`). | Aceptado | Cumple con el formato de ejecución exigido y evita excepciones no controladas, dejando listo el punto de integración para `src/renderer.py`. | `raytracer.py` **(commit 4bf1cef)** |
| 9 pruebas unitarias para escenas válidas, archivos inexistentes, JSON mal formado, campos faltantes y pruebas de CLI. | Aceptado | Cubre los requisitos de pruebas del documento oficial. | `tests/test_scene.py` **(commit 4bf1cef)** |
| Documentación con docstrings y comentarios en los tres módulos del parser y la CLI. | Aceptado | Facilita que el resto del equipo entienda el contrato de datos (`Escena`, `ConfigImagen`, `ConfigCamara`, `Luz`, `DatosEsfera`, `DatosPlano`). | `src/scene.py`, `raytracer.py` y `tests/test_scene.py` **(segundo commit en `feature/scene-cli`** |

---

### 4.1 Si la usaron para el análisis: el contraste

| | |
|---|---|
| ¿Qué encontró la herramienta que ustedes **no** habían notado? | Nos ayudó a visualizar cómo desacoplar el proyecto en módulos independientes (`vector.py`, `ray.py`, `geometry.py`, `material.py`, `camera.py`, `scene.py`, `renderer.py` y `raytracer.py`) para poder repartir las ramas entre los seis integrantes sin pisarnos el código al inicio, así como qué casos borde conviene cubrir en cada archivo de pruebas (`tests/`). También nos señaló detalles técnicos puntuales que no habíamos previsto, como que `multiprocessing.Pool.map` exige que la función esté al nivel principal del archivo recibiendo una sola tupla de argumentos, que `tests/test_renderer.py` requería mantener `_hay_sombra` y la importancia de revisar el estado de las ramas antes de integrar cambios.|
| ¿Qué *no* encontró, que en este curso sí consideramos un problema? | Como la IA no podía ver en tiempo real lo que cada integrante iba subiendo en su rama de GitHub ni ejecutar el proyecto localmente, al sugerirnos la división inicial y los archivos base asumía nombres de clases o firmas que luego chocaban con lo que otros compañeros implementaron (como `Vec3` en lugar de `Vector3D`, o los parámetros exactos de `Camera` y `Material`). Tampoco podía detectar por sí sola errores visuales en los renders `.ppm`, desajustes en las coordenadas de las escenas JSON ni garantizar que la integración entre ramas funcionara correctamente sin que nosotros resolviéramos los conflictos y corriéramos todas las pruebas en `pytest`.|
---

### 4.2 ¿Cómo verificaron que lo que incorporaron era correcto?
* Corrí `pytest -v` en la terminal y revisé que pasaran las **56 pruebas** (que había en ese momento) sin errores *(56 passed)*, incluyendo `tests/test_parallelism.py` (donde se revisa que renderizar con 1, 2 y 4 trabajadores dé exactamente los mismos colores que hacerlo secuencial y que marque error si pones 0 trabajadores), más los tests de `camera.py` y `renderer.py`. También corrí `raytracer.py` desde la terminal con mis tres escenas JSON para ver que sí se generaran las imágenes .ppm y que bajara el tiempo con varios trabajadores.
* Verificamos cada caso comparando el resultado con lo que esperábamos matemáticamente: la esfera devuelve **t = 4** en el primer impacto y **t = 2** cuando el rayo parte desde dentro; devuelve **None** cuando el rayo no la toca. También comprobamos que su normal apunte hacia afuera. Para el plano, verificamos que el rayo que lo cruza devuelva **t = 2**, que un rayo paralelo y uno cuyo cruce queda detrás del origen devuelvan **None**, y que su normal se normalice y sea constante. Todas las pruebas realizadas de geometría pasaron.
* Corrí `pytest -v` en la terminal y revisé que pasaran las **75 pruebas completas** al integrar todas las ramas del equipo **(75 passed in 1.11s)** sin errores, incluyendo `tests/test_parallelism.py` (donde se revisa que renderizar con 1, 2 y 4 trabajadores dé exactamente los mismos colores que hacerlo secuencial y que marque error si pones 0 trabajadores), más los tests de `camera.py`, `geometry.py`, `material.py`, `scene.py` y `renderer.py`.
* Rendericé desde la terminal las cuatro escenas JSON (`escena1_basica.json`, `escena2_dos_luces.json`, `escena3_benchmark.json` y `escena_extras.json`), convertí los `.ppm` resultantes a `.png` y verifiqué visualmente cada imagen (encuadre completo, sombras proyectadas, reflexión/refracción en la esfera y separación entre el cubo, cilindro, triángulo y esfera en `escena_extras.png`).
* Verifiqué las instrucciones ejecutando los comandos en PowerShell y revisando sus resultados. Comprobamos las ramas existentes, el estado del repositorio, los commits y que los cambios estuvieran correctamente subidos e integrados en GitHub. Además, después de integrar el trabajo del equipo, ejecutamos las pruebas del proyecto y comprobamos que las 75 pruebas pasaran correctamente.
* Para la clase `Vector3D` (`src/vector.py`), verificamos en `tests/test_vector.py` la suma, resta, multiplicación escalar, producto punto, producto cruz, magnitud, normalización (incluyendo el manejo de error ante el vector cero `(0, 0, 0)`), `length_squared`, `reflect` y `refract` (tanto con ángulo válido como cuando ocurre reflexión interna total), comprobando que todas las pruebas pasaran en `pytest -v`.
* Probé la CLI manualmente desde la terminal con un archivo inexistente (`python raytracer.py no_existe.json salida.ppm --trabajadores 4`) para comprobar que imprime un mensaje descriptivo en `stderr` y termina limpiamente sin lanzar un traceback.
* Se ejecutó el comando `pytest -v`. Las seis pruebas unitarias de `tests/test_material.py` fueron aprobadas. También se revisaron los cálculos de iluminación ambiental y difusa, la normalización de vectores, el bloqueo de luces por sombras y la limitación de los componentes RGB al intervalo [0,1], de acuerdo con la especificación del proyecto.
---

## 5. Reflexión

### 5.1 ¿Qué limitación concreta observaron **en esta actividad**?
La IA no puede ver al mismo tiempo lo que están subiendo los demás integrantes del equipo en otras ramas de GitHub; por eso, cuando juntamos el paralelismo con la parte de `camera.py` y `renderer.py`, hubo choques en los nombres y parámetros de las funciones y tuvimos que arreglar el merge a mano.
La herramienta no siempre conoce el estado actual de nuestro repositorio, por lo que sus indicaciones deben comprobarse antes de ejecutarlas. Fue necesario compartir los resultados de los comandos para recibir instrucciones adecuadas a la situación real del proyecto.

---

### 5.2 ¿Qué harían distinto la próxima vez?
La próxima vez nos pondríamos de acuerdo desde el primer día en los nombres exactos de las clases, funciones, parámetros y formatos de datos antes de separarnos a trabajar en ramas distintas. También integraríamos nuestros avances más seguido hacia `main` corriendo las pruebas unitarias en cada paso para evitar que se acumulen conflictos al final, y trataríamos de usar la IA meramente para resolver dudas puntuales, aclarar conceptos y revisar casos borde, en lugar de apoyarnos tanto en ella para realizar código.

---

## Firma

> Declaramos que entendemos y podemos explicar todo lo que entregamos, independientemente de las herramientas que hayamos utilizado.

| Nombre | Número de cuenta |
|---|---|
| Flores Corona Astrid | 323190642 |
| Flores Leyva Ivone Alejandra| 323129668 |
| García Herrera Valeria | 323284819 |
| Grajeda Palacios Dulce Abril | 323300120 |
| Ortiz Trujillo Jimena | 323041991 |
| Pérez Megchun Pablo de Jesús | 426008701 |