"""
LeetCode: Number of Valid Words for Each Puzzle
Difficulty: Hard
Category: Bit Manipulation / Trie
Link: https://leetcode.com/problems/number-of-valid-words-for-each-puzzle/

Approach:
- Represent words as bitmasks (26 bits).
- Use a frequency map for word masks.
- For each puzzle, generate all submasks of the puzzle characters (7 chars -> 2^6 check).
- Only consider submasks that include the first letter of the puzzle.

Time Complexity: O(Words * L + Puzzles * 2^7)
Space Complexity: O(Words)
"""

from collections import Counter

def findNumOfValidWords(words: list[str], puzzles: list[str]) -> list[int]:
    """
    NUMBER OF VALID WORDS FOR EACH PUZZLE (LeetCode)

    Reglas:
      1. La palabra debe contener la PRIMERA letra del puzzle.
      2. Cada letra de la palabra debe estar en el puzzle.
    
    Estrategia (Bitmask):
      - Como solo hay 26 letras minúsculas, usamos una máscara de bits (integer) para representar el conjunto de letras de cada palabra.
      - "ace" -> bits 'a', 'c', 'e' encendidos (10101...).
      - Guardamos en un hash map cuántas veces aparece cada máscara de palabra.
        (Nota: filtramos palabras > 7 letras si queremos optimizar, pero la regla es sobre contención, no longitud. El puzzle tiene 7 letras).
        (Update: La palabra puede ser larga, pero solo importan sus letras únicas. Si tiene letras fuera del puzzle no sirve).
      
      - Para cada puzzle:
        1. Generar máscara del puzzle.
        2. La primera letra es OBLIGATORIA.
        3. Generamos todas las sub-máscaras de las otras 6 letras.
        4. Para cada sub-máscara, le agregamos la letra obligatoria y buscamos en el hash map.
        5. Sumamos las frecuencias.
    """
    
    def get_mask(s):
        mask = 0
        for char in s:
            mask |= 1 << (ord(char) - ord('a'))
        return mask
    
    word_counts = Counter()
    for w in words:
        mask = get_mask(w)
        word_counts[mask] += 1
        
    res = []
    
    for p in puzzles:
        # Letra obligatoria (bit)
        first_mask = 1 << (ord(p[0]) - ord('a'))
        
        # Máscara de las 6 letras restantes
        # (El puzzle siempre tiene 7 letras únicas)
        remaining_mask = get_mask(p[1:])
        
        count = 0
        
        # Iterar sobre todas las sub-máscaras de las letras restantes
        # Técnica eficiente: sub = (sub - 1) & remaining_mask
        sub = remaining_mask
        while True:
            # Máscara completa = sub-máscara + letra obligatoria
            full_check = sub | first_mask
            
            if full_check in word_counts:
                count += word_counts[full_check]
                
            if sub == 0:
                break
                
            sub = (sub - 1) & remaining_mask
            
        res.append(count)
        
    return res
