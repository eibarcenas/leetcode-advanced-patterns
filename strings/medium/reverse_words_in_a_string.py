"""
LeetCode: Reverse Words in a String
Dificultad: Medium
Patrón: Simulación / manejo de cadenas
Link: https://leetcode.com/problems/reverse-words-in-a-string/
Doc: docs/patrones/simulacion.md

=== ENUNCIADO ===
  Dada una cadena s, invierte el orden de las palabras.
  Una palabra es una secuencia de caracteres distintos de espacio.
  El resultado no debe tener espacios al inicio, al final, ni repetidos en medio.

    "  el cielo   es azul  "   ->   "azul es cielo el"

=== CUÁNDO RECONOCERLO ===
  - El enunciado describe el resultado, no pide encontrar nada.
  - Todo el trabajo esta en los casos borde de los espacios.
  - En una entrevista mide limpieza, no ingenio.

=== IDEA ===
  split() sin argumentos parte por cualquier bloque de espacios y descarta los
  vacíos. Esa única decisión elimina los tres casos borde de golpe.

=== TRAZA ===
    "  el cielo   es azul  "

    split()      ->  ["el", "cielo", "es", "azul"]
                       ^ sin cadenas vacias: split() ya las descartó

    reverse()    ->  ["azul", "es", "cielo", "el"]

    " ".join()   ->  "azul es cielo el"

  La versión a mano, sin split(), es la que se pide cuando el entrevistador
  quiere ver el manejo de índices:

    i recorre de derecha a izquierda
    j marca el final de la palabra actual

      "  el cielo   es azul  "
                          ^  ^
                          i  j     ->  s[i:j] = "azul"

    saltar espacios, marcar j, retroceder hasta el siguiente espacio, cortar.

=== COMPLEJIDAD ===
  Tiempo:  O(n)
  Espacio: O(n)   la lista de palabras. En Python las cadenas son inmutables,
                  así que no existe una versión O(1) real.

=== TRAMPAS ===
  - Usar split(" ") en vez de split(): con espacios repetidos produce cadenas
    vacías que terminan como espacios dobles en la salida.
  - Concatenar con += dentro de un bucle: O(n^2). Usa join.
  - Olvidar los espacios del principio y del final.
"""

def reverseWords(s: str) -> str:
    """Invierte el orden de las palabras. Ver el encabezado del archivo."""
    # split() separa por espacios y omite vacíos
    words = s.split()
    
    # Invertir lista
    words.reverse()
    
    # Unir con espacio
    return " ".join(words)
