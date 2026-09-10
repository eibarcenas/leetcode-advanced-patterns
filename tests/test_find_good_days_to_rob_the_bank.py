import unittest

from tests.soporte import CasoDeProblema


class TestGoodDaysToRobBank(CasoDeProblema):
    problema = "find_good_days_to_rob_the_bank"
    entrada = "goodDaysToRobBank"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f([5, 3, 3, 3, 5, 6, 2], 2), [2, 3])
        self.afirmar(f([1, 1, 1, 1, 1], 0), [0, 1, 2, 3, 4], "time = 0")
        self.afirmar(f([1, 2, 3, 4, 5, 6], 3), [], "estrictamente creciente")

    def test_time_cero_devuelve_todos(self):
        self.afirmar(self.solucion()([9, 2, 7], 0), [0, 1, 2])

    def test_ventana_mas_grande_que_el_arreglo(self):
        self.afirmar(self.solucion()([1, 2, 3], 5), [])

    def test_mesetas_cuentan_como_no_crecientes(self):
        # todo igual: cualquier día con margen suficiente es bueno
        self.afirmar(self.solucion()([4, 4, 4, 4, 4], 1), [1, 2, 3])


if __name__ == "__main__":
    unittest.main()
