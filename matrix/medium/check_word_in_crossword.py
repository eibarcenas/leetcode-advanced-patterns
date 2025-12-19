"""
LeetCode: Check if Word Can Be Placed In Crossword
Difficulty: Medium
Category: Matrix / Simulation
Link: https://leetcode.com/problems/check-if-word-can-be-placed-in-crossword/

Approach:
- We need to fit the word in the board.
- Directions: Horizontal (L->R, R->L) and Vertical (T->B, B->T).
- A valid placement needs:
  - Space of exact length (bounded by # or edge).
  - Characters match or cell is ' '.
- Iterate all rows segments split by '#'. Check if segment matches `word` or `reversed(word)`.
- Do same for columns (zip(*board)).

Time Complexity: O(M * N)
Space Complexity: O(M * N) (for transposition)
"""

def placeWordInCrossword(board: list[list[str]], word: str) -> bool:
    """
    CHECK IF WORD CAN BE PLACED IN CROSSWORD (LeetCode)

    Objetivo:
      - Verificar si la palabra cabe en la grilla.
      - Debe ocupar un segmento continuo delimitado por bordes o '#'.
      - Las letras deben coincidir o ser espacios vacíos ' '.
      - Se puede leer horizontal o vertical, normal o invertida.

    Estrategia:
      - Recorrer la matriz y sus transpuesta para cubrir filas y columnas.
      - En cada fila, dividir por '#'.
      - Cada segmento resultante es un candidato.
      - Si len(segmento) == len(palabra):
        - Verificar si coincide con 'word' o 'word[::-1]'.
    """
    
    n = len(word)
    
    # Helper para verificar coincidencia
    def check(segment, target):
        for s_char, t_char in zip(segment, target):
            if s_char != ' ' and s_char != t_char:
                return False
        return True

    # Generar iterables de lineas (filas y columnas)
    rows = board
    cols = list(zip(*board))
    
    # Iterar sobre todas las líneas (normales y transpuestas)
    for line in rows + cols:
        # Convertir linea a string y luego separar
        # Nota: La matriz tiene caracteres individuales.
        # Hacemos split manual o iterativo.
        
        # Estrategia robusta: recorrer la línea e identificar segmentos
        segment = []
        for char in line:
            if char == '#':
                if len(segment) == n:
                    if check(segment, word) or check(segment, word[::-1]):
                        return True
                segment = []
            else:
                segment.append(char)
                
        # Verificar último segmento
        if len(segment) == n:
             if check(segment, word) or check(segment, word[::-1]):
                return True
                
    return False
