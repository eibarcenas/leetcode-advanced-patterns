import unittest

from tests.soporte import CasoDeProblema


class TestReverseWords(CasoDeProblema):
    problema = "reverse_words_in_a_string"
    entrada = "reverseWords"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f("the sky is blue"), "blue is sky the")
        self.afirmar(f("  hello world  "), "world hello", "espacios en los extremos")
        self.afirmar(f("a good   example"), "example good a", "espacios repetidos")

    def test_una_sola_palabra(self):
        f = self.solucion()
        self.afirmar(f("a"), "a")
        self.afirmar(f("   palabra   "), "palabra")

    def test_solo_espacios(self):
        # el enunciado garantiza al menos una palabra, pero una solución
        # que revienta aquí suele estar construyendo el resultado a mano
        self.afirmar(self.solucion()("        "), "")


if __name__ == "__main__":
    unittest.main()
