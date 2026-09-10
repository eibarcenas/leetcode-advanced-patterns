"""
LeetCode: Detect Cycles in 2D Grid
Dificultad: Medium
Patrón: DFS con padre en grafo no dirigido
Link: https://leetcode.com/problems/detect-cycles-in-2d-grid/
Doc: docs/patrones/recorridos-en-grid.md

=== ENUNCIADO ===
  Devuelve si existe un ciclo de longitud 4 o más formado por celdas
  adyacentes con el mismo carácter.

=== CUÁNDO RECONOCERLO ===
  - "detectar ciclo" en un grafo no dirigido -> DFS, no BFS.
  - La cuadrícula es el grafo; las aristas unen celdas iguales.

=== IDEA ===
  En un grafo no dirigido, encontrar un vecino ya visitado significa ciclo,
  con una única excepción: el nodo del que acabas de venir. Por eso el DFS
  arrastra la posición del padre.

    si vecino == padre        -> no es ciclo, es el camino de vuelta
    si vecino ya visitado     -> CICLO
    si no                     -> seguir bajando

  La condición "longitud >= 4" sale gratis: en una cuadrícula, cualquier ciclo
  cerrado sin repetir aristas mide al menos 4.

=== TRAZA ===
    grid = a a a a        el ciclo por el borde:
           a b b a
           a b b a           a - a - a - a
           a a a a           |           |
                             a           a
                             |           |
                             a - a - a - a

    DFS desde (0,0), padre (-1,-1)
      -> (0,1) padre (0,0)
      -> (0,2) padre (0,1)
      -> (0,3) ...
      -> baja por la columna 3, cruza la fila 3, sube por la columna 0
      -> desde (1,0) mira (0,0): visitada Y no es su padre  ->  CICLO

    El caso que exige la comprobación del padre:

      a a      (0,0) va a (0,1).
               (0,1) mira (0,0): está visitada.
               ¿ciclo? NO. Es el padre.
               Sin esa comprobación, cualquier par adyacente da un falso positivo.

=== COMPLEJIDAD ===
  Tiempo:  O(m*n)   cada celda se visita una vez
  Espacio: O(m*n)   el conjunto de visitadas y la pila de recursión

=== TRAMPAS ===
  - Olvidar el padre y reportar ciclos de dos celdas.
  - Comparar por posición y no por carácter: el DFS solo camina sobre celdas
    del mismo color que la de partida.
  - Profundidad de recursión: en un grid grande el camino puede tener cientos
    de miles de celdas. En Python conviene una pila explícita o subir el
    límite con sys.setrecursionlimit.
"""

def containsCycle(grid: list[list[str]]) -> bool:
    """DFS que ignora al padre para no ver ciclos falsos. Ver el encabezado."""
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
