"""
LeetCode: Move Pieces to Obtain a String
Difficulty: Medium
Category: Strings / Two Pointers
Link: https://leetcode.com/problems/move-pieces-to-obtain-a-string/

Approach:
- 'L' can only move left (idx decreases), 'R' can only move right (idx increases).
- '_ ' are empty spaces.
- Both strings must have same sequence of 'L' and 'R' ignoring '_'.
- For each matching 'L', index in start >= index in target.
- For each matching 'R', index in start <= index in target.

Time Complexity: O(N)
Space Complexity: O(1)
"""

def canChange(start: str, target: str) -> bool:
    """
    MOVE PIECES TO OBTAIN A STRING (LeetCode)

    Reglas:
      - 'L' solo se mueve a la izquierda si hay '_'.
      - 'R' solo se mueve a la derecha si hay '_'.
      - 'L' y 'R' no pueden saltarse entre sí.
    
    Estrategia:
      1. Verificar que 'start' y 'target' tengan los mismos caracteres L y R en el mismo orden (ignorando '_').
         Si no, es imposible porque no pueden saltarse.
      2. Verificar posiciones relativas:
         - Si encontramos una 'L', en 'start' debe estar a la derecha (o igual) que en 'target' (porque solo se mueve a izquierda).
         - Si encontramos una 'R', en 'start' debe estar a la izquierda (o igual) que en 'target' (porque solo se mueve a derecha).
    """
    if start.replace('_', '') != target.replace('_', ''):
        return False
        
    n = len(start)
    s_idx = 0
    t_idx = 0
    
    while s_idx < n and t_idx < n:
        # Encontrar siguiente pieza en start
        while s_idx < n and start[s_idx] == '_':
            s_idx += 1
            
        # Encontrar siguiente pieza en target
        while t_idx < n and target[t_idx] == '_':
            t_idx += 1
            
        # Si llegamos al final en ambos, todo bien (ya validamos el replace antes)
        if s_idx == n and t_idx == n:
            return True
            
        # Si uno termina y el otro no (no debería pasar por el replace check, pero por seguridad)
        if s_idx == n or t_idx == n:
            return False
            
        # Verificar restricciones de movimiento
        piece = start[s_idx]
        
        if piece == 'L':
            # Solo puede moverse a la izq -> start debe ser >= target
            if s_idx < t_idx:
                return False
        elif piece == 'R':
            # Solo puede moverse a la der -> start debe ser <= target
            if s_idx > t_idx:
                return False
                
        s_idx += 1
        t_idx += 1
        
    return True
