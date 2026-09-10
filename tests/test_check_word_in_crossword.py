import unittest

from tests.soporte import CasoDeProblema


class TestPlaceWordInCrossword(CasoDeProblema):
    problema = "check_word_in_crossword"
    entrada = "placeWordInCrossword"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f([["#", " ", "#"], [" ", " ", "#"], ["#", "c", " "]], "abc"), True)
        self.afirmar(f([[" ", "#", "a"], [" ", "#", "c"], [" ", "#", "a"]], "ac"), False)
        self.afirmar(f([["#", " ", "#"], [" ", " ", "#"], ["#", " ", "c"]], "ca"), True)

    def test_la_longitud_debe_ser_exacta(self):
        # el hueco mide 3 y la palabra 2: no cabe aunque las letras encajen
        self.afirmar(self.solucion()([["#", " ", " ", " ", "#"]], "ab"), False)

    def test_al_reves_tambien_cuenta(self):
        self.afirmar(self.solucion()([["a", " ", "c"]], "cba"), True)

    def test_letra_que_no_coincide(self):
        self.afirmar(self.solucion()([["a", " ", "c"]], "abd"), False)

    def test_columna_completa(self):
        self.afirmar(self.solucion()([[" "], [" "], [" "]], "abc"), True)


if __name__ == "__main__":
    unittest.main()
