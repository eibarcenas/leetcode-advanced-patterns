"""
LeetCode: Find Good Days to Rob the Bank
Dificultad: Medium
Link: https://leetcode.com/problems/find-good-days-to-rob-the-bank/
Doc: docs/patrones/sumas-prefijas.md

=== ENUNCIADO ===
  security[i] son los guardias del día i. El día i es bueno para robar si:
    - hay al menos 'time' días antes de i donde la seguridad NO subió, y
    - hay al menos 'time' días después de i donde la seguridad NO bajó.
  Devuelve todos los días buenos.

=== TU TAREA ===
  Implementa la función de abajo. Los tests son los mismos que corren contra la
  solución de referencia:

      make dojo P=find_good_days_to_rob_the_bank

  Antes de escribir código, responde en voz alta:
    1. ¿de qué patrón es este problema?
    2. ¿cuál es el estado o el invariante?
    3. ¿cuál es la complejidad objetivo, según los límites del enunciado?
    4. ¿cuáles son los tres casos borde?

  Si a los 20 minutos no sale, lee docs/patrones/sumas-prefijas.md (el patrón, no la
  solución) e inténtalo otra vez. Ver docs/como-estudiar.md.
"""

def goodDaysToRobBank(security: list[int], time: int) -> list[int]:
    raise NotImplementedError('escribe tu solución aquí')
