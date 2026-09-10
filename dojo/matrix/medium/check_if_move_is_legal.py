"""
LeetCode: Check if Move is Legal
Dificultad: Medium
Link: https://leetcode.com/problems/check-if-move-is-legal/
Doc: docs/patrones/simulacion.md

=== ENUNCIADO ===
  Tablero 8x8 con 'W', 'B' y '.'. Poner una ficha de 'color' en (rMove, cMove)
  es legal si crea al menos una "línea buena": una fila de celdas contiguas en
  alguna de las 8 direcciones, de longitud al menos 3, que empieza en la celda
  jugada, termina en una ficha del mismo color, y en medio solo tiene fichas
  del color contrario.

=== TU TAREA ===
  Implementa la función de abajo. Los tests son los mismos que corren contra la
  solución de referencia:

      make dojo P=check_if_move_is_legal

  Antes de escribir código, responde en voz alta:
    1. ¿de qué patrón es este problema?
    2. ¿cuál es el estado o el invariante?
    3. ¿cuál es la complejidad objetivo, según los límites del enunciado?
    4. ¿cuáles son los tres casos borde?

  Si a los 20 minutos no sale, lee docs/patrones/simulacion.md (el patrón, no la
  solución) e inténtalo otra vez. Ver docs/como-estudiar.md.
"""

def checkMove(board: list[list[str]], rMove: int, cMove: int, color: str) -> bool:
    raise NotImplementedError('escribe tu solución aquí')
