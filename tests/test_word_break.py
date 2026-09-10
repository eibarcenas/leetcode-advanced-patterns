import unittest

from tests.soporte import CasoDeProblema


class TestWordBreak(CasoDeProblema):
    problema = "word_break"
    entrada = "wordBreak"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f("leetcode", ["leet", "code"]), True)
        self.afirmar(f("applepenapple", ["apple", "pen"]), True, "se reutiliza apple")
        self.afirmar(f("catsandog", ["cats", "dog", "sand", "and", "cat"]), False)

    def test_una_letra(self):
        f = self.solucion()
        self.afirmar(f("a", ["a"]), True)
        self.afirmar(f("a", ["b"]), False)

    def test_el_camino_avaro_falla(self):
        # tomar siempre el trozo más largo lleva a "aaaa" + "a" y falla:
        # hay que probar todos los cortes
        self.afirmar(self.solucion()("aaaaaaa", ["aaaa", "aaa"]), True)

    def test_prefijo_valido_pero_resto_no(self):
        self.afirmar(self.solucion()("abcd", ["a", "abc", "b", "cd"]), True)
        self.afirmar(self.solucion()("abcde", ["a", "abc", "b", "cd"]), False)


if __name__ == "__main__":
    unittest.main()
