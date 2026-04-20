# curso_cursor

Repositorio de prácticas en **Python** hechas durante el curso de **Cursor**: ejercicios de consola, análisis de datos y un pequeño proyecto de conteo de palabras.

## Requisitos

- **Python 3.10+** (recomendado; `analisis.py` usa anotaciones de tipo con `list[...]`).
- Opcional: **matplotlib** para generar el gráfico de dispersión en `analisis.py`:
  ```bash
  pip install matplotlib
  ```

## Contenido del repositorio

| Archivo / carpeta | Descripción |
|-------------------|-------------|
| `prueba.py` | Saludo y bucle de ejemplo con Cursor. |
| `ejercicio_autocompletar.py` | Lista de cuadrados de los primeros *n* naturales. |
| `fizzbuzz.py` | Clásico FizzBuzz del 1 al 50. |
| `calculadora.py` | Calculadora interactiva (suma, resta, multiplicación, división). |
| `primos.py` | Comprueba si un número es primo de forma interactiva. |
| `analisis.py` | Lee un CSV, muestra media, mediana y desviación por columna y opcionalmente un gráfico de dispersión. |
| `dispersion_datos.png` | Salida del gráfico (si ya ejecutaste `analisis.py` con datos válidos). |
| `contador_palabras/` | Contador de palabras y frecuencias desde un archivo de texto (`contador.py`, `ejemplo.txt`). |

## Cómo ejecutar los scripts

Desde la raíz del proyecto:

```bash
python3 prueba.py
python3 fizzbuzz.py
python3 calculadora.py
python3 primos.py
python3 ejercicio_autocompletar.py
python3 analisis.py
```

Para el contador de palabras:

```bash
python3 contador_palabras/contador.py
```

Te pedirá la ruta a un archivo de texto; podés probar con `contador_palabras/ejemplo.txt` usando la ruta absoluta o relativa.

## Análisis de datos (`analisis.py`)

El script busca un archivo **`datos.csv`** en el directorio padre del repositorio (por ejemplo, si el proyecto está en `Documentos/curso _cursor`, espera `Documentos/datos.csv`). El CSV debe tener una fila de encabezados y columnas numéricas.

Si matplotlib no está instalado, el script igual muestra las estadísticas; solo omitirá o avisará sobre el gráfico.

## Licencia

Uso personal / educativo. Ajustá esta sección si publicás el repo con una licencia concreta.
