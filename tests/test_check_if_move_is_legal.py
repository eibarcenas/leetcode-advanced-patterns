import unittest

from tests.soporte import CasoDeProblema

TABLERO_1 = [
    [".", ".", ".", "B", ".", "W", ".", "."],
    [".", ".", ".", "W", ".", ".", ".", "."],
    [".", ".", ".", "W", ".", ".", ".", "."],
    [".", ".", ".", "W", ".", ".", ".", "."],
    ["W", "B", "B", ".", "W", "W", "W", "B"],
    [".", ".", ".", "B", ".", ".", ".", "."],
    [".", ".", ".", "B", ".", ".", ".", "."],
    [".", ".", ".", "W", ".", ".", ".", "."],
]

TABLERO_2 = [
    ["B", "B", ".", "B", "B", ".", "B", "B"],
    ["B", "B", ".", "B", "B", ".", "B", "B"],
    [".", ".", ".", ".", ".", ".", ".", "."],
    ["B", "B", ".", "B", "B", ".", "B", "B"],
    ["B", "B", ".", "B", "B", ".", "B", "B"],
    [".", ".", ".", ".", ".", ".", ".", "."],
    ["B", "B", ".", "B", "B", ".", "B", "B"],
    ["B", "B", ".", "B", "B", ".", "B", "B"],
]


def vacio():
    return [["." for _ in range(8)] for _ in range(8)]


class TestCheckMove(CasoDeProblema):
    problema = "check_if_move_is_legal"
    entrada = "checkMove"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f(TABLERO_1, 4, 3, "B"), True)
        self.afirmar(f(TABLERO_2, 4, 4, "W"), False)

    def test_longitud_dos_no_basta(self):
        # la línea debe medir al menos 3: ficha nueva, al menos un contrario, cierre
        tablero = vacio()
        tablero[0][1] = "W"
        self.afirmar(self.solucion()(tablero, 0, 0, "W"), False)

    def test_linea_minima_valida(self):
        tablero = vacio()
        tablero[0][1] = "B"
        tablero[0][2] = "W"
        self.afirmar(self.solucion()(tablero, 0, 0, "W"), True)

    def test_un_hueco_rompe_la_linea(self):
        tablero = vacio()
        tablero[0][1] = "B"
        tablero[0][3] = "W"
        self.afirmar(self.solucion()(tablero, 0, 0, "W"), False)

    def test_linea_diagonal(self):
        tablero = vacio()
        tablero[1][1] = "B"
        tablero[2][2] = "W"
        self.afirmar(self.solucion()(tablero, 0, 0, "W"), True)

    def test_sin_cierre_llega_al_borde(self):
        tablero = vacio()
        tablero[0][1] = "B"
        tablero[0][2] = "B"
        self.afirmar(self.solucion()(tablero, 0, 0, "W"), False)


if __name__ == "__main__":
    unittest.main()
