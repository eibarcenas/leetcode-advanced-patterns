import unittest

from tests.soporte import CasoDeProblema


class TestMaxSlidingWindow(CasoDeProblema):
    problema = "sliding_window_maximum"
    entrada = "maxSlidingWindow"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7])
        self.afirmar(f([1], 1), [1])

    def test_ventana_de_uno(self):
        self.afirmar(self.solucion()([1, -1], 1), [1, -1])

    def test_ventana_del_tamano_del_arreglo(self):
        self.afirmar(self.solucion()([9, 2, 4], 3), [9])

    def test_el_maximo_expira(self):
        # el 7 domina hasta que sale de la ventana: si no se expira el
        # frente, la respuesta sigue diciendo 7
        self.afirmar(self.solucion()([7, 2, 4, 1, 1], 2), [7, 4, 4, 1])

    def test_decreciente(self):
        self.afirmar(self.solucion()([5, 4, 3, 2, 1], 2), [5, 4, 3, 2])

    def test_valores_repetidos(self):
        self.afirmar(self.solucion()([3, 3, 3, 3], 2), [3, 3, 3])


if __name__ == "__main__":
    unittest.main()
