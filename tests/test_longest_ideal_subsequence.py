import unittest

from tests.soporte import CasoDeProblema


class TestLongestIdealString(CasoDeProblema):
    problema = "longest_ideal_subsequence"
    entrada = "longestIdealString"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f("acfgbd", 2), 4, "acbd")
        self.afirmar(f("abcd", 3), 4)

    def test_k_cero_solo_admite_letras_repetidas(self):
        f = self.solucion()
        self.afirmar(f("abcde", 0), 1)
        self.afirmar(f("aabaa", 0), 4)

    def test_una_sola_letra(self):
        self.afirmar(self.solucion()("z", 0), 1)

    def test_k_grande_toma_todo(self):
        self.afirmar(self.solucion()("zaqxsw", 25), 6)

    def test_el_rango_no_se_sale_del_abecedario(self):
        # con 'a' y k = 5 el rango baja de 0: una solución que indexa
        # dp[curr - k] sin recortar revienta o lee basura
        self.afirmar(self.solucion()("aaa", 5), 3)


if __name__ == "__main__":
    unittest.main()
