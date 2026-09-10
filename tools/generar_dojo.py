"""
Genera las plantillas vacías de dojo/ a partir de las soluciones de referencia.

Cada plantilla conserva el encabezado hasta el ENUNCIADO (para saber qué se pide)
y descarta la idea, la traza y las trampas (para que tengas que encontrarlas).
Las firmas se copian tal cual: los tests las buscan por nombre.

    python3 tools/generar_dojo.py            crea solo las que faltan
    python3 tools/generar_dojo.py --forzar   regenera todas, borrando tu trabajo
    python3 tools/generar_dojo.py word_break regenera solo ese problema
"""

import ast
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
CORTE = "=== CUÁNDO RECONOCERLO ==="

AVISO = """
=== TU TAREA ===
  Implementa la función de abajo. Los tests son los mismos que corren contra la
  solución de referencia:

      make dojo P={corto}

  Antes de escribir código, responde en voz alta:
    1. ¿de qué patrón es este problema?
    2. ¿cuál es el estado o el invariante?
    3. ¿cuál es la complejidad objetivo, según los límites del enunciado?
    4. ¿cuáles son los tres casos borde?

  Si a los 20 minutos no sale, lee {doc} (el patrón, no la
  solución) e inténtalo otra vez. Ver docs/como-estudiar.md.
"""


def recortar(doc: str, corto: str) -> str:
    lineas = doc.strip("\n").splitlines()
    salida = []
    ruta_doc = "docs/patrones/"

    for linea in lineas:
        if linea.startswith(CORTE):
            break
        if linea.startswith("Patrón:"):
            continue  # el patrón es justo lo que tienes que descubrir
        if linea.startswith("Doc:"):
            ruta_doc = linea.split(":", 1)[1].strip()
        salida.append(linea)

    while salida and not salida[-1].strip():
        salida.pop()

    return "\n".join(salida) + "\n" + AVISO.format(corto=corto, doc=ruta_doc)


def sin_implementar() -> ast.Raise:
    return ast.Raise(
        exc=ast.Call(
            func=ast.Name(id="NotImplementedError", ctx=ast.Load()),
            args=[ast.Constant(value="escribe tu solución aquí")],
            keywords=[],
        ),
        cause=None,
    )


def vaciar(nodo):
    if isinstance(nodo, ast.ClassDef):
        metodos = [vaciar(h) for h in nodo.body if isinstance(h, ast.FunctionDef)]
        return ast.ClassDef(
            name=nodo.name,
            bases=[],
            keywords=[],
            body=metodos or [sin_implementar()],
            decorator_list=[],
        )
    return ast.FunctionDef(
        name=nodo.name,
        args=nodo.args,
        body=[sin_implementar()],
        decorator_list=[],
        returns=nodo.returns,
        type_comment=None,
    )


def plantilla(fuente: str, corto: str) -> str:
    arbol = ast.parse(fuente)
    doc = ast.get_docstring(arbol) or ""
    partes = ['"""\n' + recortar(doc, corto).strip("\n") + '\n"""\n']

    for nodo in arbol.body:
        if isinstance(nodo, (ast.FunctionDef, ast.ClassDef)):
            vacio = vaciar(nodo)
            ast.fix_missing_locations(vacio)
            partes.append(ast.unparse(vacio) + "\n")

    return "\n".join(partes)


def main() -> int:
    args = sys.argv[1:]
    forzar = "--forzar" in args
    filtro = [a for a in args if not a.startswith("-")]

    sys.path.insert(0, str(RAIZ))
    from tests.soporte import CATALOGO

    creadas = saltadas = 0
    for corto, rel in sorted(CATALOGO.items()):
        if filtro and corto not in filtro:
            continue

        destino = RAIZ / "dojo" / (rel + ".py")
        if destino.exists() and not (forzar or filtro):
            saltadas += 1
            continue

        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(plantilla((RAIZ / (rel + ".py")).read_text(), corto))
        creadas += 1
        print("creada", destino.relative_to(RAIZ))

    print(f"\n{creadas} plantillas escritas, {saltadas} intactas")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
