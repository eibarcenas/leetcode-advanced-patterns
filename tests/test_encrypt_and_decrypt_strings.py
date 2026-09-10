import unittest

from tests.soporte import CasoDeProblema


class TestEncrypter(CasoDeProblema):
    problema = "encrypt_and_decrypt_strings"
    entrada = "Encrypter"

    def nuevo(self):
        Encrypter = self.solucion()
        return Encrypter(
            ["a", "b", "c", "d"],
            ["ei", "zf", "ei", "am"],
            ["abcd", "acbd", "adbc", "badc", "dacb", "cadb", "cbda", "abad"],
        )

    def test_ejemplo_de_leetcode(self):
        e = self.nuevo()
        self.afirmar(e.encrypt("abcd"), "eizfeiam")
        self.afirmar(e.decrypt("eizfeiam"), 2, "abcd y abad")

    def test_letra_sin_clave_devuelve_vacio(self):
        Encrypter = self.solucion()
        e = Encrypter(["a"], ["ei"], ["ab"])
        self.afirmar(e.encrypt("ab"), "", "la 'b' no tiene clave")
        self.afirmar(e.decrypt("ei"), 0, "\"ab\" no se pudo cifrar, no cuenta")

    def test_cadena_no_producible(self):
        self.afirmar(self.nuevo().decrypt("zzzz"), 0)

    def test_el_estado_persiste_entre_llamadas(self):
        e = self.nuevo()
        self.afirmar(e.decrypt("eizfeiam"), 2)
        self.afirmar(e.encrypt("a"), "ei")
        self.afirmar(e.decrypt("eizfeiam"), 2, "encrypt no debe alterar el conteo")


if __name__ == "__main__":
    unittest.main()
