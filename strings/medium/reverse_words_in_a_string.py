"""
LeetCode: Reverse Words in a String
Difficulty: Medium
Category: Strings
Link: https://leetcode.com/problems/reverse-words-in-a-string/

Approach:
- Standard built-in split and reverse.
- split() handles multiple spaces automatically.
- Reverse the list of words.
- Join with single space.

Time Complexity: O(N)
Space Complexity: O(N)
"""

def reverseWords(s: str) -> str:
    """
    REVERSE WORDS IN A STRING (LeetCode)

    Objetivo:
      - Invertir el orden de las palabras.
      - Eliminar espacios extra (leading, trailing, y múltiples en el medio).

    Estrategia:
      - Python `s.split()` sin argumentos separa por cualquier whitespace y elimina vacíos.
      - Luego invertimos la lista.
      - Unimos con un solo espacio.
    """
    # split() separa por espacios y omite vacíos
    words = s.split()
    
    # Invertir lista
    words.reverse()
    
    # Unir con espacio
    return " ".join(words)
