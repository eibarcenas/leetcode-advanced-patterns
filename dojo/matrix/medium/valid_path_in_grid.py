"""
LeetCode: Check if There is a Valid Path in a Grid
Dificultad: Medium
Link: https://leetcode.com/problems/check-if-there-is-a-valid-path-in-a-grid/
Doc: docs/patrones/recorridos-en-grid.md

=== ENUNCIADO ===
  Cada celda contiene un tubo de uno de seis tipos. Devuelve si existe un
  camino de (0,0) a (m-1,n-1) siguiendo los tubos.

    1: izquierda-derecha     4: derecha-abajo
    2: arriba-abajo          5: izquierda-arriba
    3: izquierda-abajo       6: derecha-arriba

=== TU TAREA ===
  Implementa la función de abajo. Los tests son los mismos que corren contra la
  solución de referencia:

      make dojo P=valid_path_in_grid

  Antes de escribir código, responde en voz alta:
    1. ¿de qué patrón es este problema?
    2. ¿cuál es el estado o el invariante?
    3. ¿cuál es la complejidad objetivo, según los límites del enunciado?
    4. ¿cuáles son los tres casos borde?

  Si a los 20 minutos no sale, lee docs/patrones/recorridos-en-grid.md (el patrón, no la
  solución) e inténtalo otra vez. Ver docs/como-estudiar.md.
"""

def hasValidPath(grid: list[list[int]]) -> bool:
    raise NotImplementedError('escribe tu solución aquí')
