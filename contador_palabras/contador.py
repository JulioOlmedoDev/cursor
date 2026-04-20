# Programa para contar palabras en un archivo de texto
# 1. Pedir al usuario la ruta de un archivo de texto.
# 2. Leer el contenido del archivo.
# 3. Separar en palabras.
# 4. Contar número total de palabras.
# 5. Mostrar las 10 palabras más frecuentes y su conteo.

archivo = input("Introduce la ruta del archivo de texto: ")

try:

    with open(archivo, "r", encoding="utf-8") as f:
        contenido = f.read()

        palabras = contenido.split()

        print(f"El archivo tiene {len(palabras)} palabras.")

        contador_palabras = {}

        for palabra in palabras:
            if palabra in contador_palabras:
                contador_palabras[palabra] += 1
            else:
                contador_palabras[palabra] = 1

        palabras_ordenadas = sorted(contador_palabras.items(), key=lambda x: x[1], reverse=True)

        print("\nLas 10 palabras más frecuentes son:")
        for palabra, conteo in palabras_ordenadas[:10]:
            print(f"{palabra}: {conteo}")

except FileNotFoundError:
    print(f"El archivo {archivo} no existe.")
except Exception as e:
    print(f"Error al procesar el archivo: {e}")
    print("Por favor, verifica la ruta del archivo y el formato de codificación.")
    print("Si el archivo está en otro idioma, asegúrate de usar la codificación correcta.")