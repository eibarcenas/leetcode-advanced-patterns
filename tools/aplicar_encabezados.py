"""
Reemplaza el docstring de módulo de cada solución por el encabezado estandarizado
y deja el docstring de la función en una sola línea, para que el encabezado sea la
única fuente de verdad.

Uso:  python3 tools/aplicar_encabezados.py encabezados/<archivo>.py
El archivo de entrada define un diccionario ENCABEZADOS: ruta -> texto.
"""

import ast
import pathlib
import sys


def reemplazar_docstring_modulo(fuente: str, nuevo: str) -> str:
    arbol = ast.parse(fuente)
    lineas = fuente.splitlines(keepends=True)

    cuerpo = arbol.body
    if cuerpo and isinstance(cuerpo[0], ast.Expr) and isinstance(cuerpo[0].value, ast.Constant) \
            and isinstance(cuerpo[0].value.value, str):
        ini = cuerpo[0].lineno - 1
        fin = cuerpo[0].end_lineno
    else:
        ini = fin = 0

    bloque = '"""\n' + nuevo.strip("\n") + '\n"""\n'
    return "".join(lineas[:ini]) + bloque + "".join(lineas[fin:])


def compactar_docstring_funcion(fuente: str, resumen: str) -> str:
    arbol = ast.parse(fuente)
    lineas = fuente.splitlines(keepends=True)
    cortes = []

    for nodo in arbol.body:
        if not isinstance(nodo, (ast.FunctionDef, ast.ClassDef)):
            continue
        c = nodo.body
        if c and isinstance(c[0], ast.Expr) and isinstance(c[0].value, ast.Constant) \
                and isinstance(c[0].value.value, str):
            sangria = " " * (c[0].col_offset)
            cortes.append((c[0].lineno - 1, c[0].end_lineno, sangria))

    for ini, fin, sangria in reversed(cortes):
        lineas[ini:fin] = [f'{sangria}"""{resumen}"""\n']

    return "".join(lineas)


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2

    spec = {}
    exec(pathlib.Path(sys.argv[1]).read_text(), spec)
    raiz = pathlib.Path(__file__).resolve().parent.parent

    for rel, datos in spec["ENCABEZADOS"].items():
        ruta = raiz / rel
        fuente = ruta.read_text()
        fuente = reemplazar_docstring_modulo(fuente, datos["encabezado"])
        fuente = compactar_docstring_funcion(fuente, datos["resumen"])
        ast.parse(fuente)  # falla ruidosamente antes de escribir basura
        ruta.write_text(fuente)
        print("ok", rel)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
