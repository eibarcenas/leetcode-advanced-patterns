import unittest

from tests.soporte import CasoDeProblema


class TestFindNumOfValidWords(CasoDeProblema):
    problema = "number_of_valid_words_for_each_puzzle"
    entrada = "findNumOfValidWords"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(
            f(["aaaa", "asas", "able", "ability", "actt", "actor", "access"],
              ["aboveyz", "abrodyz", "abslute", "absoryz", "actresz", "gaswxyz"]),
            [1, 1, 3, 2, 4, 0],
        )
        self.afirmar(
            f(["apple", "pleas", "please"],
              ["aelwxyz", "aelpxyz", "aelpsxy", "saelpxy", "xaelpsy"]),
            [0, 1, 3, 2, 0],
        )

    def test_la_primera_letra_es_obligatoria(self):
        # "bc" usa solo letras del acertijo, pero no contiene la 'a'
        self.afirmar(self.solucion()(["bc"], ["abcdefg"]), [0])

    def test_las_repeticiones_no_importan(self):
        self.afirmar(self.solucion()(["aaaaa", "a"], ["abcdefg"]), [2])

    def test_una_letra_fuera_descalifica(self):
        self.afirmar(self.solucion()(["az"], ["abcdefg"]), [0])


if __name__ == "__main__":
    unittest.main()
