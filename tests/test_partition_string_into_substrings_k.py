import unittest

from tests.soporte import CasoDeProblema


class TestMinimumPartition(CasoDeProblema):
    problema = "partition_string_into_substrings_k"
    entrada = "minimumPartition"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f("165462", 60), 4, "16 | 54 | 6 | 2")
        self.afirmar(f("238182", 5), -1, "el 8 solo ya supera k")

    def test_un_solo_digito(self):
        f = self.solucion()
        self.afirmar(f("1", 1), 1)
        self.afirmar(f("9", 8), -1)

    def test_todo_cabe_en_un_trozo(self):
        self.afirmar(self.solucion()("123", 1000), 1)

    def test_ceros_a_la_izquierda(self):
        # "0" vale 0 y siempre cabe; el greedy no debe atorarse con él
        self.afirmar(self.solucion()("0000", 1), 1)

    def test_cada_digito_su_propio_trozo(self):
        self.afirmar(self.solucion()("987654", 9), 6)


if __name__ == "__main__":
    unittest.main()
