"""
Prueba de estrés: compara tu solución del dojo contra la de referencia sobre
entradas aleatorias pequeñas, y te imprime el primer caso donde difieran.

Es la forma más barata de descubrir que un greedy es incorrecto o que falta un
caso borde. Media hora mirando el código no encuentra lo que esto encuentra en
diez segundos.

    python3 tools/estres.py word_break            300 casos (por omisión)
    python3 tools/estres.py word_break 5000       más casos
    python3 tools/estres.py                       lista los problemas cubiertos
"""

import importlib.util
import pathlib
import random
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

from tests.soporte import CATALOGO  # noqa: E402


def _cargar(rel: str, etiqueta: str):
    ruta = RAIZ / (rel + ".py")
    spec = importlib.util.spec_from_file_location(etiqueta + rel, ruta)
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo


def letras(n, alfabeto="abc"):
    return "".join(random.choice(alfabeto) for _ in range(n))


def matriz(m, n, valores):
    return [[random.choice(valores) for _ in range(n)] for _ in range(m)]


# nombre corto -> (nombre de la función, generador de argumentos)
GENERADORES = {
    "reverse_words_in_a_string": ("reverseWords", lambda: (
        "".join(random.choice("ab  ") for _ in range(random.randint(0, 12))),
    )),
    "maximum_matrix_sum": ("maxMatrixSum", lambda: (
        matriz(random.randint(1, 3), random.randint(1, 3), [-3, -2, -1, 0, 1, 2, 3]),
    )),
    "find_good_days_to_rob_the_bank": ("goodDaysToRobBank", lambda: (
        [random.randint(0, 4) for _ in range(random.randint(1, 9))],
        random.randint(0, 3),
    )),
    "move_pieces_to_obtain_string": ("canChange", lambda: _piezas()),
    "word_break": ("wordBreak", lambda: (
        letras(random.randint(1, 10), "ab"),
        list({letras(random.randint(1, 3), "ab") for _ in range(4)}),
    )),
    "partition_string_into_substrings_k": ("minimumPartition", lambda: (
        "".join(random.choice("0123456789") for _ in range(random.randint(1, 8))),
        random.randint(0, 200),
    )),
    "longest_ideal_subsequence": ("longestIdealString", lambda: (
        letras(random.randint(1, 12), "abcdef"),
        random.randint(0, 5),
    )),
    "non_overlapping_palindrome_substrings": ("maxPalindromes", lambda: (
        letras(random.randint(1, 12), "ab"),
        random.randint(1, 5),
    )),
    "number_of_longest_increasing_subsequence": ("findNumberOfLIS", lambda: (
        [random.randint(0, 6) for _ in range(random.randint(1, 9))],
    )),
    "longest_arithmetic_subsequence": ("longestArithSeqLength", lambda: (
        [random.randint(0, 8) for _ in range(random.randint(2, 9))],
    )),
    "best_team_with_no_conflicts": ("bestTeamScore", lambda: _equipo()),
    "sum_of_imbalance_numbers": ("sumImbalanceNumbers", lambda: (
        [random.randint(1, 6) for _ in range(random.randint(1, 8))],
    )),
    "valid_path_in_grid": ("hasValidPath", lambda: (
        matriz(random.randint(1, 3), random.randint(1, 3), [1, 2, 3, 4, 5, 6]),
    )),
    "detect_cycles_in_2d_grid": ("containsCycle", lambda: (
        matriz(random.randint(1, 4), random.randint(1, 4), ["a", "b"]),
    )),
    "check_if_move_is_legal": ("checkMove", lambda: _othello()),
    "check_word_in_crossword": ("placeWordInCrossword", lambda: (
        matriz(random.randint(1, 4), random.randint(1, 4), ["#", " ", "a", "b"]),
        letras(random.randint(1, 4), "ab"),
    )),
    "number_of_orders_in_backlog": ("getNumberOfBacklogOrders", lambda: (
        [[random.randint(1, 9), random.randint(1, 5), random.randint(0, 1)]
         for _ in range(random.randint(1, 8))],
    )),
    "maximum_spending_after_buying_items": ("maxSpending", lambda: _tiendas()),
    "minimum_obstacle_removal": ("minimumObstacles", lambda: _obstaculos()),
    "contain_virus": ("containVirus", lambda: (
        matriz(random.randint(1, 4), random.randint(1, 4), [0, 0, 1]),
    )),
    "sliding_window_maximum": ("maxSlidingWindow", lambda: _ventana()),
    "number_of_valid_words_for_each_puzzle": ("findNumOfValidWords", lambda: _acertijos()),
    "longest_common_suffix_queries": ("stringIndices", lambda: (
        [letras(random.randint(1, 4), "ab") for _ in range(random.randint(1, 4))],
        [letras(random.randint(1, 4), "ab") for _ in range(random.randint(1, 4))],
    )),
}


def _piezas():
    n = random.randint(1, 8)
    piezas = [random.choice("LR_") for _ in range(n)]
    otro = piezas[:]
    random.shuffle(otro)
    return ("".join(piezas), "".join(otro))


def _equipo():
    n = random.randint(1, 7)
    return ([random.randint(1, 9) for _ in range(n)],
            [random.randint(1, 5) for _ in range(n)])


def _othello():
    tablero = matriz(8, 8, [".", ".", "B", "W"])
    r, c = random.randrange(8), random.randrange(8)
    tablero[r][c] = "."
    return (tablero, r, c, random.choice("BW"))


def _tiendas():
    m, n = random.randint(1, 3), random.randint(1, 4)
    return ([sorted((random.randint(1, 20) for _ in range(n)), reverse=True)
             for _ in range(m)],)


def _obstaculos():
    g = matriz(random.randint(1, 4), random.randint(1, 4), [0, 0, 1])
    g[0][0] = 0
    g[-1][-1] = 0
    return (g,)


def _ventana():
    n = random.randint(1, 9)
    return ([random.randint(-5, 5) for _ in range(n)], random.randint(1, n))


def _acertijos():
    import string
    acertijos = []
    for _ in range(random.randint(1, 3)):
        acertijos.append("".join(random.sample(string.ascii_lowercase[:10], 7)))
    palabras = [letras(random.randint(1, 5), "abcdefghij")
                for _ in range(random.randint(1, 6))]
    return (palabras, acertijos)


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__)
        print("Problemas cubiertos:\n")
        for nombre in sorted(GENERADORES):
            print("   ", nombre)
        faltan = sorted(set(CATALOGO) - set(GENERADORES))
        if faltan:
            print("\nSin generador (problemas de diseño, se prueban con make dojo):\n")
            for nombre in faltan:
                print("   ", nombre)
        return 2

    corto = sys.argv[1]
    veces = int(sys.argv[2]) if len(sys.argv) > 2 else 300

    if corto not in GENERADORES:
        print(f"'{corto}' no tiene generador de casos aleatorios.")
        return 2

    atributo, generar = GENERADORES[corto]
    rel = CATALOGO[corto]

    if not (RAIZ / "dojo" / (rel + ".py")).exists():
        print("no existe la plantilla en dojo/: corre `make dojo-init`")
        return 2

    referencia = getattr(_cargar(rel, "ref_"), atributo)
    mia = getattr(_cargar("dojo/" + rel, "dojo_"), atributo)

    import copy
    for i in range(veces):
        args = generar()
        try:
            esperado = referencia(*copy.deepcopy(args))
        except Exception as e:  # entrada que ni la referencia acepta: se descarta
            continue
        try:
            obtenido = mia(*copy.deepcopy(args))
        except NotImplementedError:
            print("todavía no has implementado nada en dojo/" + rel + ".py")
            return 1
        except Exception as e:
            print(f"caso {i}: tu solución lanzó {type(e).__name__}: {e}")
            print("  entrada:", args)
            return 1

        if obtenido != esperado:
            print(f"DIFIEREN en el caso {i}\n")
            print("  entrada:  ", args)
            print("  esperado: ", esperado)
            print("  obtenido: ", obtenido)
            return 1

    print(f"{veces} casos aleatorios, ninguna diferencia.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
