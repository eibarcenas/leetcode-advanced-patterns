import unittest

from tests.soporte import CasoDeProblema


class TestStringIndices(CasoDeProblema):
    problema = "longest_common_suffix_queries"
    entrada = "stringIndices"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f(["abcd", "bcd", "xbcd"], ["cd", "bcd", "xyz"]), [1, 1, 1])
        self.afirmar(
            f(["abcdefgh", "poiuygh", "ghghgh"], ["gh", "acbfgh", "acbfegh"]),
            [2, 0, 2],
        )

    def test_sin_sufijo_comun_gana_la_mas_corta(self):
        # ninguna comparte sufijo con "xyz": responde la más corta del contenedor
        self.afirmar(self.solucion()(["aaa", "bb"], ["xyz"]), [1])

    def test_desempate_por_indice(self):
        # misma longitud y mismo sufijo: gana el índice menor
        self.afirmar(self.solucion()(["ab", "cb"], ["b"]), [0])

    def test_desempate_por_longitud(self):
        # "b" es más corta que "ab", así que gana aunque llegue después
        self.afirmar(self.solucion()(["ab", "b"], ["b"]), [1])


if __name__ == "__main__":
    unittest.main()
