import unittest

from tests.soporte import CasoDeProblema


class TestSumImbalanceNumbers(CasoDeProblema):
    problema = "sum_of_imbalance_numbers"
    entrada = "sumImbalanceNumbers"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f([2, 3, 1, 4]), 3)
        self.afirmar(f([1, 3, 3, 3, 5]), 8)

    def test_un_elemento(self):
        self.afirmar(self.solucion()([7]), 0, "un subarreglo de uno nunca desbalancea")

    def test_todos_iguales(self):
        self.afirmar(self.solucion()([4, 4, 4]), 0, "sin huecos")

    def test_consecutivos_no_dejan_hueco(self):
        self.afirmar(self.solucion()([1, 2, 3, 4]), 0)

    def test_los_repetidos_no_cuentan_dos_veces(self):
        # el 1 aparece dos veces: al insertarlo la segunda vez el
        # desbalance no debe cambiar
        self.afirmar(self.solucion()([1, 3, 1]), 3)


if __name__ == "__main__":
    unittest.main()
