"""
LeetCode: Longest Common Suffix Queries
Dificultad: Hard
Patrón: Trie de sufijos con respuesta precalculada por nodo
Link: https://leetcode.com/problems/longest-common-suffix-queries/
Doc: docs/patrones/trie.md

=== ENUNCIADO ===
  Para cada consulta, devuelve el índice de la palabra de wordsContainer que
  comparte con ella el sufijo común más largo. Desempates: primero la palabra
  más corta; a igual longitud, el índice menor.

=== CUÁNDO RECONOCERLO ===
  - Muchas consultas contra muchas palabras, sobre prefijos o sufijos.
  - El producto consultas x palabras no cabe: hace falta una estructura.

=== IDEA ===
  Un trie solo entiende prefijos, así que se insertan las palabras AL REVÉS y
  las consultas también: el problema de sufijos se vuelve uno de prefijos.

  Además, en cada nodo del camino se guarda el índice del mejor candidato visto
  hasta ahora, aplicando el desempate al insertar. Así responder una consulta
  es solo bajar por el trie y leer el nodo más profundo alcanzado.

=== TRAZA ===
    wordsContainer = ["abcd", "bcd", "xbcd"]

    trie de las palabras invertidas ("dcba", "dcb", "dcbx"):

        raíz  [mejor = 1]        <-- sufijo vacío: gana "bcd", la más corta
          |
          d   [mejor = 1]
          |
          c   [mejor = 1]
          |
          b   [mejor = 1]
         / \
        a   x
      (0)  (2)

    consulta "cd"   -> al revés "dc"  -> bajo d, bajo c   -> nodo con mejor = 1
    consulta "bcd"  -> al revés "dcb" -> bajo d, c, b     -> mejor = 1
    consulta "xyz"  -> al revés "zyx" -> no hay 'z' en la raíz
                                      -> me quedo en la raíz -> mejor = 1

    respuesta: [1, 1, 1]

  Por qué invertir convierte sufijos en prefijos:

    "abcd" y "xbcd" comparten el SUFIJO "bcd"
    "dcba" y "dcbx" comparten el PREFIJO "dcb"      es lo mismo, visto al revés

  El desempate, aplicado en CADA nodo del camino al insertar:

    si el nodo no tiene candidato          -> este
    si esta palabra es más corta           -> este
    si mide igual y llegó antes            -> el que ya estaba

=== COMPLEJIDAD ===
  Tiempo:  O(suma de longitudes del contenedor + suma de longitudes de consultas)
  Espacio: O(suma de longitudes del contenedor)

=== TRAMPAS ===
  - Olvidar que la raíz representa el sufijo vacío y necesita candidato. Es la
    respuesta cuando la consulta no comparte nada, y el bug clásico aquí.
  - Actualizar el candidato solo en el nodo final del camino.
  - Invertir el orden del desempate: primero longitud, después índice.
  - Insertar las palabras al derecho.
"""

class TrieNode:
    def __init__(self):
        self.children = {}
        self.idx = -1  # Índice de la "mejor" palabra en este subárbol

def stringIndices(wordsContainer: list[str], wordsQuery: list[str]) -> list[int]:
    """Trie de palabras invertidas con el mejor candidato por nodo. Ver el encabezado."""
    
    root = TrieNode()
    
    # Helper para decidir cuál índice es mejor
    def is_better(curr_i, best_i):
        if best_i == -1: return True
        len_curr = len(wordsContainer[curr_i])
        len_best = len(wordsContainer[best_i])
        if len_curr < len_best: return True
        if len_curr == len_best and curr_i < best_i: return True
        return False

    # Insertar todas las palabras
    for i, word in enumerate(wordsContainer):
        node = root
        if is_better(i, node.idx):
            node.idx = i
            
        for char in reversed(word):
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
            
            if is_better(i, node.idx):
                node.idx = i
                
    ans = []
    
    for q in wordsQuery:
        node = root
        for char in reversed(q):
            if char in node.children:
                node = node.children[char]
            else:
                break
        ans.append(node.idx)
        
    return ans
