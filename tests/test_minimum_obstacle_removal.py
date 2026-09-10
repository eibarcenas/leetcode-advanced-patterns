import unittest

from tests.soporte import CasoDeProblema


class TestMinimumObstacles(CasoDeProblema):
    problema = "minimum_obstacle_removal"
    entrada = "minimumObstacles"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f([[0, 1, 1], [1, 1, 0], [1, 1, 0]]), 2)
        self.afirmar(f([[0, 1, 0, 0, 0], [0, 1, 0, 1, 0], [0, 0, 0, 1, 0]]), 0)

    def test_una_sola_celda(self):
        self.afirmar(self.solucion()([[0]]), 0)

    def test_el_camino_corto_no_es_el_barato(self):
        # en línea recta hay 3 obstáculos; rodeando por abajo, ninguno
        self.afirmar(self.solucion()([[0, 1, 1, 1, 0], [0, 0, 0, 0, 0]]), 0)

    def test_todo_obstaculos(self):
        # llegar a la esquina exige atravesar dos celdas con obstáculo
        self.afirmar(self.solucion()([[0, 1], [1, 1]]), 2)


if __name__ == "__main__":
    unittest.main()
