"""
LeetCode: Detect Cycles in 2D Grid
Difficulty: Medium
Category: Matrix / DFS
Link: https://leetcode.com/problems/detect-cycles-in-2d-grid/

Approach:
- DFS to detect cycle in undirected graph style (grid adjacent same chars).
- Keep track of visited.
- Pass (parent_r, parent_c) to DFS to avoid trivial cycle back to parent.
- If we hit a visited node that is NOT parent, cycle detected.

Time Complexity: O(M * N)
Space Complexity: O(M * N)
"""

def containsCycle(grid: list[list[str]]) -> bool:
    """
    DETECT CYCLES IN 2D GRID (LeetCode)

    Objetivo:
      - Detectar si existe un ciclo de longitud >= 4 con el mismo carácter.

    Estrategia DFS:
      - Recorrer cada celda no visitada como inicio de DFS.
      - En DFS, mover a vecinos con el mismo carácter.
      - Para evitar detectar el regreso inmediato A->B->A, pasamos el padre (anterior) en la recursión.
      - Si encontramos un vecino ya visitado que NO es el padre -> Ciclo encontrado.
    """
    m, n = len(grid), len(grid[0])
    visited = set()
    
    def dfs(r, c, pr, pc, char):
        visited.add((r, c))
        
        # Direcciones: solo cardinales
        dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < m and 0 <= nc < n:
                if grid[nr][nc] == char:
                    if (nr, nc) not in visited:
                        if dfs(nr, nc, r, c, char):
                            return True
                    elif (nr, nc) != (pr, pc):
                        # Visitado y no es el padre -> Ciclo
                        return True
        return False

    for i in range(m):
        for j in range(n):
            if (i, j) not in visited:
                if dfs(i, j, -1, -1, grid[i][j]):
                    return True
                    
    return False
