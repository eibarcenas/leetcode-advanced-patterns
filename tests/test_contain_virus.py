import unittest

from tests.soporte import CasoDeProblema


class TestContainVirus(CasoDeProblema):
    problema = "contain_virus"
    entrada = "containVirus"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(
            f([[0, 1, 0, 0, 0, 0, 0, 1],
               [0, 1, 0, 0, 0, 0, 0, 1],
               [0, 0, 0, 0, 0, 0, 0, 1],
               [0, 0, 0, 0, 0, 0, 0, 0]]),
            10,
        )
        self.afirmar(f([[1, 1, 1], [1, 0, 1], [1, 1, 1]]), 4, "un hueco encerrado")
        self.afirmar(
            f([[1, 1, 1, 0, 0, 0, 0, 0, 0],
               [1, 0, 1, 0, 1, 1, 1, 1, 1],
               [1, 1, 1, 0, 0, 0, 0, 0, 0]]),
            13,
        )

    def test_sin_virus(self):
        self.afirmar(self.solucion()([[0, 0], [0, 0]]), 0)

    def test_todo_infectado_no_amenaza_nada(self):
        self.afirmar(self.solucion()([[1, 1], [1, 1]]), 0)

    def test_una_sola_region(self):
        # un virus aislado con 2 celdas sanas alrededor: se amuralla el día 1
        self.afirmar(self.solucion()([[1, 0, 0]]), 1)


if __name__ == "__main__":
    unittest.main()
