"""Tests para la lógica de conteo de palabras."""
import tempfile
import unittest
from pathlib import Path

from contador import estadisticas_palabras


class TestEstadisticasPalabras(unittest.TestCase):
    def test_texto_vacio(self) -> None:
        total, ordenadas = estadisticas_palabras("")
        self.assertEqual(total, 0)
        self.assertEqual(ordenadas, [])

    def test_una_sola_palabra(self) -> None:
        total, ordenadas = estadisticas_palabras("hola")
        self.assertEqual(total, 1)
        self.assertEqual(ordenadas, [("hola", 1)])

    def test_frecuencias_y_orden(self) -> None:
        total, ordenadas = estadisticas_palabras("hola mundo hola")
        self.assertEqual(total, 3)
        self.assertEqual(ordenadas[0], ("hola", 2))
        self.assertEqual(ordenadas[1], ("mundo", 1))

    def test_saltos_de_linea_cuentan_como_separadores(self) -> None:
        total, _ = estadisticas_palabras("a\nb\tc")
        self.assertEqual(total, 3)

    def test_archivo_utf8_integracion(self) -> None:
        texto = "café pan pan pan"
        with tempfile.NamedTemporaryFile(
            mode="w", encoding="utf-8", suffix=".txt", delete=False
        ) as tmp:
            tmp.write(texto)
            ruta = tmp.name
        try:
            contenido = Path(ruta).read_text(encoding="utf-8")
            total, ordenadas = estadisticas_palabras(contenido)
            self.assertEqual(total, 4)
            self.assertEqual(ordenadas[0], ("pan", 3))
            self.assertEqual(ordenadas[1], ("café", 1))
        finally:
            Path(ruta).unlink(missing_ok=True)


if __name__ == "__main__":
    unittest.main()
