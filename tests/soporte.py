"""
Soporte de los tests: decide de dónde se carga cada solución.

Por omisión carga la solución de referencia del repo. Con la variable de entorno
DOJO=1 carga la versión que estás escribiendo tú en dojo/. Los tests son los mismos
en ambos casos: eso es todo el punto.

    make test                 -> referencia
    make dojo                 -> tu versión
    make dojo P=word_break    -> tu versión, un solo problema
"""

import importlib.util
import os
import pathlib
import sys
import unittest

RAIZ = pathlib.Path(__file__).resolve().parent.parent

# nombre corto -> ruta relativa sin extensión
CATALOGO = {
    "number_of_valid_words_for_each_puzzle": "arrays/hard/number_of_valid_words_for_each_puzzle",
    "sliding_window_maximum": "arrays/hard/sliding_window_maximum",
    "sum_of_imbalance_numbers": "arrays/hard/sum_of_imbalance_numbers",
    "best_team_with_no_conflicts": "arrays/medium/best_team_with_no_conflicts",
    "find_good_days_to_rob_the_bank": "arrays/medium/find_good_days_to_rob_the_bank",
    "longest_arithmetic_subsequence": "arrays/medium/longest_arithmetic_subsequence",
    "number_of_longest_increasing_subsequence": "arrays/medium/number_of_longest_increasing_subsequence",
    "number_of_orders_in_backlog": "arrays/medium/number_of_orders_in_backlog",
    "contain_virus": "matrix/hard/contain_virus",
    "maximum_spending_after_buying_items": "matrix/hard/maximum_spending_after_buying_items",
    "minimum_obstacle_removal": "matrix/hard/minimum_obstacle_removal",
    "check_if_move_is_legal": "matrix/medium/check_if_move_is_legal",
    "check_word_in_crossword": "matrix/medium/check_word_in_crossword",
    "detect_cycles_in_2d_grid": "matrix/medium/detect_cycles_in_2d_grid",
    "maximum_matrix_sum": "matrix/medium/maximum_matrix_sum",
    "valid_path_in_grid": "matrix/medium/valid_path_in_grid",
    "encrypt_and_decrypt_strings": "strings/hard/encrypt_and_decrypt_strings",
    "longest_common_suffix_queries": "strings/hard/longest_common_suffix_queries",
    "non_overlapping_palindrome_substrings": "strings/hard/non_overlapping_palindrome_substrings",
    "longest_ideal_subsequence": "strings/medium/longest_ideal_subsequence",
    "move_pieces_to_obtain_string": "strings/medium/move_pieces_to_obtain_string",
    "partition_string_into_substrings_k": "strings/medium/partition_string_into_substrings_k",
    "reverse_words_in_a_string": "strings/medium/reverse_words_in_a_string",
    "word_break": "strings/medium/word_break",
}

_cache = {}


def usando_dojo() -> bool:
    return os.environ.get("DOJO") == "1"


def ruta_de(nombre: str) -> pathlib.Path:
    rel = CATALOGO[nombre] + ".py"
    return RAIZ / ("dojo/" + rel if usando_dojo() else rel)


def cargar(nombre: str):
    """Importa el módulo de un problema y lo devuelve."""
    if nombre in _cache:
        return _cache[nombre]

    ruta = ruta_de(nombre)
    if not ruta.exists():
        raise unittest.SkipTest(
            f"falta {ruta.relative_to(RAIZ)} -- corre `make dojo-init` para crear la plantilla"
        )

    clave = ("dojo_" if usando_dojo() else "ref_") + nombre
    spec = importlib.util.spec_from_file_location(clave, ruta)
    modulo = importlib.util.module_from_spec(spec)
    sys.modules[clave] = modulo
    spec.loader.exec_module(modulo)
    _cache[nombre] = modulo
    return modulo


def funcion(nombre: str, atributo: str):
    """Devuelve la función (o clase) que resuelve el problema."""
    modulo = cargar(nombre)
    if not hasattr(modulo, atributo):
        raise AssertionError(
            f"{ruta_de(nombre).name} no define '{atributo}'. "
            f"Respeta el nombre: los tests lo buscan tal cual."
        )
    return getattr(modulo, atributo)


class CasoDeProblema(unittest.TestCase):
    """Base de todos los tests. Traduce NotImplementedError a un mensaje útil."""

    problema = None
    entrada = None

    def solucion(self):
        return funcion(self.problema, self.entrada)

    def afirmar(self, obtenido, esperado, caso=""):
        self.assertEqual(
            obtenido,
            esperado,
            msg=f"{self.problema} {caso}: esperaba {esperado!r}, obtuve {obtenido!r}",
        )
