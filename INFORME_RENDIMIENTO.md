# Informe de rendimiento — Ray Tracer

## 1. Entorno de pruebas

- **Procesador:** AMD Ryzen 5 7520U with Radeon Graphics.
- **Núcleos físicos:** 4.
- **Procesadores lógicos:** 8.
- **Sistema operativo:** Windows.
- **Lenguaje:** Python 3.12.10.
- **Escena utilizada:** `scenes/escena3_benchmark.json`.
- **Resolución:** 400 × 225 píxeles.

## 2. Metodología

Se evaluó el rendimiento del trazador de rayos utilizando 1, 2, 4 y 8 procesos trabajadores. Para cada configuración se realizaron tres ejecuciones y se calculó el tiempo promedio.

Los tiempos se midieron con `Measure-Command` desde PowerShell, incluyendo el inicio del intérprete de Python, la carga de la escena y el renderizado.

## 3. Resultados

| Trabajadores | Ejecución 1 (s) | Ejecución 2 (s) | Ejecución 3 (s) | Promedio (s) | Speedup | Eficiencia |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 3.917196 | 3.849327 | 3.742274 | 3.836266 | 1.000× | 100 % |
| 2 | 2.836361 | 3.032311 | 3.136888 | 3.001853 | 1.278× | 63.90 % |
| 4 | 2.313305 | 2.615619 | 2.390234 | 2.439719 | 1.572× | 39.31 % |
| 8 | 2.144941 | 2.469966 | 2.170094 | 2.261667 | 1.696× | 21.20 % |

## 4. Análisis

El mejor tiempo promedio se obtuvo con 8 trabajadores, con 2.261667 segundos, frente a los 3.836266 segundos del modo secuencial. Esto representa una reducción aproximada del 41.05 % en el tiempo de ejecución.

Sin embargo, la aceleración no fue proporcional al número de trabajadores. La eficiencia disminuyó al aumentar los procesos debido al costo de creación y coordinación de procesos, así como a las partes secuenciales del programa.

Este comportamiento se relaciona con la ley de Amdahl, que establece que la porción secuencial de un programa limita la aceleración máxima que puede conseguirse mediante paralelismo.

## 5. Verificación de resultados

Se compararon los archivos PPM generados con 1, 2, 4 y 8 trabajadores mediante SHA-256. Los cuatro archivos produjeron el mismo hash:

`1DD71FCDFD3419F17EAA6C780D970DE52513687A7C954E8101252BAF282AE693`

Por lo tanto, las cuatro configuraciones generaron imágenes idénticas byte por byte.

## 6. Conclusión

El renderizado paralelo permitió reducir el tiempo promedio de ejecución respecto al modo secuencial. La configuración de 8 trabajadores obtuvo el mejor resultado en las pruebas realizadas, aunque la mejora fue limitada por los costos asociados al paralelismo.

Se comprobó que el uso de múltiples procesos conserva la exactitud del resultado gráfico, ya que todas las configuraciones generaron archivos PPM idénticos.