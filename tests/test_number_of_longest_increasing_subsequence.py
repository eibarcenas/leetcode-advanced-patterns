import unittest

from tests.soporte import CasoDeProblema


class TestFindNumberOfLIS(CasoDeProblema):
    problema = "number_of_longest_increasing_subsequence"
    entrada = "findNumberOfLIS"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f([1, 3, 5, 4, 7]), 2, "[1,3,5,7] y [1,3,4,7]")
        self.afirmar(f([2, 2, 2, 2, 2]), 5, "cinco LIS de longitud 1")

    def test_un_solo_elemento(self):
        self.afirmar(self.solucion()([1]), 1)

    def test_estrictamente_creciente(self):
        self.afirmar(self.solucion()([1, 2, 3, 4]), 1)

    def test_estrictamente_decreciente(self):
        self.afirmar(self.solucion()([4, 3, 2, 1]), 4)

    def test_sumar_en_vez_de_reemplazar(self):
        # [1,2,4,3,5,4,7,2] tiene varias LIS de longitud 4:
        # el caso rompe las soluciones que suman cuando debían reemplazar
        self.afirmar(self.solucion()([1, 2, 4, 3, 5, 4, 7, 2]), 3)


if __name__ == "__main__":
    unittest.main()
