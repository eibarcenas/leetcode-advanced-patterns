import unittest

from tests.soporte import CasoDeProblema


class TestGetNumberOfBacklogOrders(CasoDeProblema):
    problema = "number_of_orders_in_backlog"
    entrada = "getNumberOfBacklogOrders"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f([[10, 5, 0], [15, 2, 1], [25, 1, 1], [30, 4, 0]]), 6)
        self.afirmar(
            f([[7, 1000000000, 1], [15, 3, 0], [5, 999999995, 0], [5, 1, 1]]),
            999999984,
            "hay que aplicar el módulo",
        )

    def test_una_sola_orden(self):
        self.afirmar(self.solucion()([[10, 5, 0]]), 5)

    def test_cruce_exacto_vacia_el_libro(self):
        self.afirmar(self.solucion()([[10, 5, 0], [10, 5, 1]]), 0)

    def test_cruce_parcial(self):
        # la venta consume 3 de las 5 compras; quedan 2
        self.afirmar(self.solucion()([[10, 5, 0], [10, 3, 1]]), 2)

    def test_precios_que_no_cruzan(self):
        self.afirmar(self.solucion()([[10, 1, 0], [20, 1, 1]]), 2)


if __name__ == "__main__":
    unittest.main()
