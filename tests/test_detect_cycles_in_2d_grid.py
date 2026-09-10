import unittest

from tests.soporte import CasoDeProblema


class TestContainsCycle(CasoDeProblema):
    problema = "detect_cycles_in_2d_grid"
    entrada = "containsCycle"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(
            f([["a", "a", "a", "a"],
               ["a", "b", "b", "a"],
               ["a", "b", "b", "a"],
               ["a", "a", "a", "a"]]),
            True,
        )
        self.afirmar(
            f([["c", "c", "c", "a"],
               ["c", "d", "c", "c"],
               ["c", "c", "e", "c"],
               ["f", "c", "c", "c"]]),
            True,
        )
        self.afirmar(
            f([["a", "b", "b"],
               ["b", "z", "b"],
               ["b", "b", "a"]]),
            False,
        )

    def test_dos_celdas_no_son_ciclo(self):
        # sin la comprobación del padre, este caso reporta un ciclo falso
        self.afirmar(self.solucion()([["a", "a"]]), False)

    def test_ciclo_minimo_de_cuatro(self):
        self.afirmar(self.solucion()([["a", "a"], ["a", "a"]]), True)

    def test_una_sola_celda(self):
        self.afirmar(self.solucion()([["x"]]), False)


if __name__ == "__main__":
    unittest.main()
