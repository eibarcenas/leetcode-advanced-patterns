import unittest

from tests.soporte import CasoDeProblema


class TestMaximumMatrixSum(CasoDeProblema):
    problema = "maximum_matrix_sum"
    entrada = "maxMatrixSum"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f([[1, -1], [-1, 1]]), 4, "dos negativos, paridad par")
        self.afirmar(f([[1, 2, 3], [-1, -2, -3], [1, 2, 3]]), 16, "tres negativos")

    def test_una_sola_celda(self):
        f = self.solucion()
        self.afirmar(f([[5]]), 5)
        self.afirmar(f([[-1]]), -1, "sin vecino no hay operación posible")

    def test_el_cero_absorbe_el_signo(self):
        # con un 0 en la matriz, el negativo sobrante se puede empujar hasta él
        # y desaparece: la penalización es 2*0 = 0
        self.afirmar(self.solucion()([[-1, 0, -1, -1]]), 3)

    def test_todos_negativos_en_cantidad_par(self):
        self.afirmar(self.solucion()([[-2, -3], [-4, -5]]), 14)


if __name__ == "__main__":
    unittest.main()
