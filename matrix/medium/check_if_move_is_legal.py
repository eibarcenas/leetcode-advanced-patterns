"""
LeetCode: Check if Move is Legal
Difficulty: Medium
Category: Matrix / Simulation
Link: https://leetcode.com/problems/check-if-move-is-legal/

Approach:
- 8 directions.
- For each direction, first cell must be opposite color.
- Continue until same color -> valid.
- If hit edge or empty -> invalid for that direction.

Time Complexity: O(1) (Board is fixed 8x8, or O(max(M,N)))
Space Complexity: O(1)
"""

def checkMove(board: list[list[str]], rMove: int, cMove: int, color: str) -> bool:
    """
    CHECK IF MOVE IS LEGAL (LeetCode)

    Objetivo:
      - Verificar si poner una ficha de 'color' en (rMove, cMove) forma una "Good Line".
      - Una Good Line empieza en la nueva ficha, sigue con 1+ fichas del color opuesto,
        y termina con una ficha del mismo 'color'.

    Estrategia:
      - Revisar las 8 direcciones desde (rMove, cMove).
      - En cada dirección, avanzar:
        - El primer paso DEBE ser color opuesto.
        - Seguir avanzando mientras sea color opuesto.
        - Si encontramos el color original -> True.
        - Si encontramos '.' o borde -> esa dirección falla.
    """
    rows = 8
    cols = 8
    dirs = [
        (0, 1), (0, -1), (1, 0), (-1, 0),
        (1, 1), (1, -1), (-1, 1), (-1, -1)
    ]
    
    op_color = 'W' if color == 'B' else 'B'
    
    for dr, dc in dirs:
        r, c = rMove + dr, cMove + dc
        count_op = 0
        
        while 0 <= r < rows and 0 <= c < cols:
            if board[r][c] == op_color:
                count_op += 1
                r += dr
                c += dc
            elif board[r][c] == color:
                # Encontramos el cierre. Debe haber al menos 1 opuesto en medio.
                if count_op >= 1:
                    return True
                else:
                    break # Inmeditamente mismo color -> invalido
            else:
                # Encontramos '.' -> invalido
                break
                
    return False
