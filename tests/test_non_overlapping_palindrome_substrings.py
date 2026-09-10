import unittest

from tests.soporte import CasoDeProblema


class TestMaxPalindromes(CasoDeProblema):
    problema = "non_overlapping_palindrome_substrings"
    entrada = "maxPalindromes"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f("abaccdbbd", 3), 2, "aba y dbbd")
        self.afirmar(f("adbcda", 2), 0, "no hay palíndromo de longitud >= 2")

    def test_k_uno_cada_letra_cuenta(self):
        self.afirmar(self.solucion()("abc", 1), 3)

    def test_no_se_pueden_solapar(self):
        # "aaaa" con k = 2 admite "aa" + "aa", no tres
        self.afirmar(self.solucion()("aaaa", 2), 2)

    def test_conviene_el_corto_no_el_largo(self):
        # tomar "aaaaa" entero daría 1; tomar "aa" y "aa" da 2
        self.afirmar(self.solucion()("aaaaa", 2), 2)

    def test_k_mayor_que_la_cadena(self):
        self.afirmar(self.solucion()("aba", 5), 0)


if __name__ == "__main__":
    unittest.main()
