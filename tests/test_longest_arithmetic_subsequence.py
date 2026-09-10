import unittest

from tests.soporte import CasoDeProblema


class TestLongestArithSeqLength(CasoDeProblema):
    problema = "longest_arithmetic_subsequence"
    entrada = "longestArithSeqLength"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f([3, 6, 9, 12]), 4, "diferencia 3")
        self.afirmar(f([9, 4, 7, 2, 10]), 3, "[4,7,10]")
        self.afirmar(f([20, 1, 15, 3, 10, 5, 8]), 4, "[20,15,10,5]")

    def test_dos_elementos_siempre_son_aritmeticos(self):
        self.afirmar(self.solucion()([1, 100]), 2)

    def test_diferencia_negativa(self):
        self.afirmar(self.solucion()([10, 7, 4, 1]), 4)

    def test_diferencia_cero(self):
        self.afirmar(self.solucion()([5, 5, 5, 5]), 4)


if __name__ == "__main__":
    unittest.main()
