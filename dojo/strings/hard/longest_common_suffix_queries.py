"""
LeetCode: Longest Common Suffix Queries
Dificultad: Hard
Link: https://leetcode.com/problems/longest-common-suffix-queries/
Doc: docs/patrones/trie.md

=== ENUNCIADO ===
  Para cada consulta, devuelve el índice de la palabra de wordsContainer que
  comparte con ella el sufijo común más largo. Desempates: primero la palabra
  más corta; a igual longitud, el índice menor.

=== TU TAREA ===
  Implementa la función de abajo. Los tests son los mismos que corren contra la
  solución de referencia:

      make dojo P=longest_common_suffix_queries

  Antes de escribir código, responde en voz alta:
    1. ¿de qué patrón es este problema?
    2. ¿cuál es el estado o el invariante?
    3. ¿cuál es la complejidad objetivo, según los límites del enunciado?
    4. ¿cuáles son los tres casos borde?

  Si a los 20 minutos no sale, lee docs/patrones/trie.md (el patrón, no la
  solución) e inténtalo otra vez. Ver docs/como-estudiar.md.
"""

class TrieNode:

    def __init__(self):
        raise NotImplementedError('escribe tu solución aquí')

def stringIndices(wordsContainer: list[str], wordsQuery: list[str]) -> list[int]:
    raise NotImplementedError('escribe tu solución aquí')
