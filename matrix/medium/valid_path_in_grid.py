"""
LeetCode: Check if There is a Valid Path in a Grid
Difficulty: Medium
Category: Matrix / BFS
Link: https://leetcode.com/problems/check-if-there-is-a-valid-path-in-a-grid/

Approach:
- Grid cells have street types (1-6).
- Standard BFS/DFS.
- Need a mapping of "where can I go from type X" AND "can type Y accept me from direction D".
- e.g., Type 1 (Left-Right) at (r,c) can go Right to (r, c+1) only if (r, c+1) has a type that connects Left.

Time Complexity: O(M * N)
Space Complexity: O(M * N)
"""

from collections import deque

def hasValidPath(grid: list[list[int]]) -> bool:
    """
    CHECK IF THERE IS A VALID PATH IN A GRID (LeetCode)

    Objetivo:
      - Ir de (0,0) a (m-1, n-1) siguiendo las tuberías.

    Estrategia BFS:
      - Definir las direcciones permitidas para cada tipo de celda.
      - Al intentar movernos de A -> B, validar:
        1. Que el movimiento sea válido para la pieza en A.
        2. Que la pieza en B tenga conexión hacia A (compatibilidad).
    """
    m, n = len(grid), len(grid[0])
    
    # Direcciones: (dr, dc)
    # Definimos qué puertos tiene cada pieza.
    # U=Up, D=Down, L=Left, R=Right
    # 1: L-R, 2: U-D, 3: L-D, 4: R-D, 5: L-U, 6: R-U
    
    # Mapeo: Tipo -> Set de direcciones SALIENTES permitidas
    # Usaremos vectores: (0,1) Right, (0,-1) Left, (1,0) Down, (-1,0) Up
    DIRS = {
        1: [(0, -1), (0, 1)],
        2: [(-1, 0), (1, 0)],
        3: [(0, -1), (1, 0)],
        4: [(0, 1), (1, 0)],
        5: [(0, -1), (-1, 0)],
        6: [(0, 1), (-1, 0)]
    }
    
    q = deque([(0, 0)])
    visited = set([(0, 0)])
    
    while q:
        r, c = q.popleft()
        
        if r == m - 1 and c == n - 1:
            return True
            
        current_type = grid[r][c]
        
        for dr, dc in DIRS[current_type]:
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < m and 0 <= nc < n and (nr, nc) not in visited:
                neighbor_type = grid[nr][nc]
                
                # Verificar 'back connection':
                # El vecino debe tener una conexión que apunte exactamente OPUESTA a (dr, dc).
                # Es decir, si voy Right (0,1), el vecino debe conectar Left (0,-1).
                required_back_dir = (-dr, -dc)
                if required_back_dir in DIRS[neighbor_type]:
                    visited.add((nr, nc))
                    q.append((nr, nc))
                    
    return False
