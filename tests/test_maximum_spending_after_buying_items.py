import unittest

from tests.soporte import CasoDeProblema


class TestMaxSpending(CasoDeProblema):
    problema = "maximum_spending_after_buying_items"
    entrada = "maxSpending"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f([[8, 5, 2], [6, 4, 1], [9, 7, 3]]), 285)
        self.afirmar(f([[10, 8, 6, 4, 2], [9, 7, 5, 3, 2]]), 386)

    def test_una_sola_tienda(self):
        # 3*1 + 2*2 + 1*3 no: solo se compra el de más a la derecha,
        # así que el orden es 1, 2, 3 -> 1*1 + 2*2 + 3*3
        self.afirmar(self.solucion()([[3, 2, 1]]), 14)

    def test_un_solo_articulo(self):
        self.afirmar(self.solucion()([[7]]), 7)

    def test_dos_tiendas_de_un_articulo(self):
        # se compra primero el barato: 2*1 + 5*2
        self.afirmar(self.solucion()([[5], [2]]), 12)


if __name__ == "__main__":
    unittest.main()
