"""
LeetCode: Longest Common Suffix Queries
Difficulty: Hard
Category: Trie
Link: https://leetcode.com/problems/longest-common-suffix-queries/

Approach:
- We need longest common SUFFIX -> Use Trie with reversed words.
- Each node in Trie should store the index of the best word passing through (or ending at) that node.
- 'Best' criteria: 1. Longest length (Actually criteria is NOT longest length. Problem asks for longest common suff, AND if multiple, shortest word length, then smallest index).
  - Let's clarify: query q. Find word w that maximizes length(LCS(q, w)). If tie, min length(w). If tie, min index(w).
- Trie Node Logic: As we insert, we update each node on the path with the 'best word found so far in this subtree'.
- Search: match reversed query as deep as possible. The node where we stop has the precomputed answer.

Time Complexity: O(TotalChars)
Space Complexity: O(TotalChars * 26)
"""

class TrieNode:
    def __init__(self):
        self.children = {}
        self.idx = -1  # Índice de la "mejor" palabra en este subárbol

def stringIndices(wordsContainer: list[str], wordsQuery: list[str]) -> list[int]:
    """
    LONGEST COMMON SUFFIX QUERIES (LeetCode)

    Objetivo:
      - Para cada query, buscar en wordsContainer la palabra que comparta el sufijo más largo.
      - Desempates: 1) Menor longitud de palabra. 2) Menor índice original.

    Estrategia Trie Inverso:
      1. Insertar palabras al revés en un Trie.
      2. En cada nodo del Trie, guardamos el índice de la "mejor" palabra que pasa por ahí.
         - Al insertar una palabra 'w' en índice 'current_idx', en cada paso comparamos con el 'best_idx' guardado en el nodo:
           - Si len(wordsContainer[current_idx]) < len(wordsContainer[best_idx]) -> actualizamos.
           - Si len es igual, pero current_idx < best_idx -> actualizamos.
      3. Para responder query: buscar la palabra invertida en el Trie. Llegar lo más profundo posible.
         El 'idx' en el último nodo alcanzado es la respuesta.
    """
    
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
