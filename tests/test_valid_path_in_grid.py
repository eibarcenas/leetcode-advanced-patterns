import unittest

from tests.soporte import CasoDeProblema


class TestHasValidPath(CasoDeProblema):
    problema = "valid_path_in_grid"
    entrada = "hasValidPath"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f([[2, 4, 3], [6, 5, 2]]), True)
        self.afirmar(f([[1, 2, 1], [1, 2, 1]]), False)
        self.afirmar(f([[1, 1, 2]]), False, "el tubo 2 es vertical, no conecta")

    def test_una_sola_celda(self):
        self.afirmar(self.solucion()([[2]]), True, "origen y destino coinciden")

    def test_conexion_debe_ser_mutua(self):
        # el tubo 1 apunta a la derecha, pero el 2 de al lado es vertical:
        # una solución que solo mira la celda de origen dice True
        self.afirmar(self.solucion()([[1, 2]]), False)

    def test_camino_recto(self):
        self.afirmar(self.solucion()([[1, 1, 1, 1]]), True)


if __name__ == "__main__":
    unittest.main()
