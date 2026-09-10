"""
LeetCode: Contain Virus
Dificultad: Hard
Link: https://leetcode.com/problems/contain-virus/
Doc: docs/patrones/simulacion.md

=== ENUNCIADO ===
  Cuadrícula con 0 (sana) y 1 (infectada). Cada noche el virus se expande a
  las celdas sanas adyacentes. Cada día se amuralla UNA región: la que amenaza
  más celdas sanas. Devuelve el total de muros construidos hasta que ya no
  haya expansión posible.

=== TU TAREA ===
  Implementa la función de abajo. Los tests son los mismos que corren contra la
  solución de referencia:

      make dojo P=contain_virus

  Antes de escribir código, responde en voz alta:
    1. ¿de qué patrón es este problema?
    2. ¿cuál es el estado o el invariante?
    3. ¿cuál es la complejidad objetivo, según los límites del enunciado?
    4. ¿cuáles son los tres casos borde?

  Si a los 20 minutos no sale, lee docs/patrones/simulacion.md (el patrón, no la
  solución) e inténtalo otra vez. Ver docs/como-estudiar.md.
"""

def containVirus(isInfected: list[list[int]]) -> int:
    raise NotImplementedError('escribe tu solución aquí')
