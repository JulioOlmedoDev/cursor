import csv
import statistics
from pathlib import Path


def cargar_csv(ruta: Path) -> tuple[list[str], list[list[float]]]:
    with ruta.open(newline="", encoding="utf-8") as f:
        lector = csv.reader(f)
        encabezados = next(lector)
        filas: list[list[float]] = []
        for fila in lector:
            if not fila or all(c.strip() == "" for c in fila):
                continue
            filas.append([float(x) for x in fila])
    return encabezados, filas


def columnas_a_listas(encabezados: list[str], filas: list[list[float]]) -> dict[str, list[float]]:
    n = len(encabezados)
    datos: dict[str, list[float]] = {h: [] for h in encabezados}
    for fila in filas:
        for i in range(min(n, len(fila))):
            datos[encabezados[i]].append(fila[i])
    return datos


def graficar_dispersion(
    x: list[float],
    y: list[float],
    etiqueta_x: str,
    etiqueta_y: str,
    salida: Path,
) -> None:
    import matplotlib.pyplot as plt

    plt.figure(figsize=(7, 5))
    plt.scatter(x, y, alpha=0.85, edgecolors="black", linewidths=0.4)
    plt.xlabel(etiqueta_x)
    plt.ylabel(etiqueta_y)
    plt.title(f"{etiqueta_y} frente a {etiqueta_x}")
    plt.grid(True, linestyle="--", alpha=0.4)
    plt.tight_layout()
    plt.savefig(salida, dpi=120)
    plt.close()


def main() -> None:
    ruta = Path(__file__).resolve().parent.parent / "datos.csv"
    encabezados, filas = cargar_csv(ruta)
    por_columna = columnas_a_listas(encabezados, filas)

    print(f"Archivo: {ruta.name}\n")
    for nombre in encabezados:
        valores = por_columna[nombre]
        if not valores:
            print(f"{nombre}: (sin datos)")
            continue
        media = statistics.mean(valores)
        mediana = statistics.median(valores)
        if len(valores) < 2:
            desv = float("nan")
        else:
            desv = statistics.stdev(valores)
        print(f"{nombre}:")
        print(f"  Media:               {media:.6g}")
        print(f"  Mediana:             {mediana:.6g}")
        print(f"  Desviación estándar: {desv:.6g}")
        print()

    if len(encabezados) >= 2:
        c0, c1 = encabezados[0], encabezados[1]
        vx, vy = por_columna[c0], por_columna[c1]
        if len(vx) == len(vy) and len(vx) > 0:
            salida_grafico = Path(__file__).resolve().parent / "dispersion_datos.png"
            try:
                graficar_dispersion(vx, vy, c0, c1, salida_grafico)
            except ImportError:
                print(
                    "Gráfico de dispersión: instalá matplotlib con "
                    "`pip install matplotlib` y volvé a ejecutar."
                )
            else:
                print(f"Gráfico de dispersión guardado en: {salida_grafico}")


if __name__ == "__main__":
    main()
