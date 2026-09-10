import unittest

from tests.soporte import CasoDeProblema


class TestBestTeamScore(CasoDeProblema):
    problema = "best_team_with_no_conflicts"
    entrada = "bestTeamScore"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f([1, 3, 5, 10, 15], [1, 2, 3, 4, 5]), 34, "todos caben")
        self.afirmar(f([4, 5, 6, 5], [2, 1, 2, 1]), 16, "misma edad, sin conflicto")
        self.afirmar(f([1, 2, 3, 5], [8, 9, 10, 1]), 6)

    def test_un_jugador(self):
        self.afirmar(self.solucion()([9], [30]), 9)

    def test_el_desempate_del_ordenamiento_importa(self):
        # misma edad y puntajes distintos: nunca hay conflicto entre ellos,
        # así que el equipo son los dos. Ordenar mal descarta uno.
        self.afirmar(self.solucion()([10, 20], [30, 30]), 30)

    def test_el_mejor_equipo_no_incluye_al_mayor_puntaje(self):
        # el 100 es joven y bloquea a todos los viejos con menos puntos
        self.afirmar(self.solucion()([100, 40, 40, 40], [1, 5, 6, 7]), 120)


if __name__ == "__main__":
    unittest.main()
