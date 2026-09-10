import unittest

from tests.soporte import CasoDeProblema


class TestCanChange(CasoDeProblema):
    problema = "move_pieces_to_obtain_string"
    entrada = "canChange"

    def test_ejemplos_de_leetcode(self):
        f = self.solucion()
        self.afirmar(f("_L__R__R_", "L______RR"), True)
        self.afirmar(f("R_L_", "__LR"), False, "R y L tendrían que cruzarse")
        self.afirmar(f("_R", "R_"), False, "R no puede ir a la izquierda")

    def test_direcciones_permitidas(self):
        f = self.solucion()
        self.afirmar(f("_L", "L_"), True, "L sí puede ir a la izquierda")
        self.afirmar(f("R_", "_R"), True, "R sí puede ir a la derecha")
        self.afirmar(f("L_", "_L"), False, "L no puede ir a la derecha")

    def test_mismo_string(self):
        self.afirmar(self.solucion()("L_R", "L_R"), True)

    def test_distinto_numero_de_piezas(self):
        f = self.solucion()
        self.afirmar(f("LR_", "L__"), False, "sobra una pieza")
        self.afirmar(f("_LR", "L_R"), True, "la L avanza, la R se queda")
        self.afirmar(f("_LR", "LR_"), False, "la R tendría que retroceder")

    def test_orden_relativo_distinto(self):
        self.afirmar(self.solucion()("LR", "RL"), False)


if __name__ == "__main__":
    unittest.main()
