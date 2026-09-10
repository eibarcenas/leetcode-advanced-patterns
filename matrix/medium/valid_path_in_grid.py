"""
LeetCode: Check if There is a Valid Path in a Grid
Dificultad: Medium
Patrón: BFS con aristas condicionales
Link: https://leetcode.com/problems/check-if-there-is-a-valid-path-in-a-grid/
Doc: docs/patrones/recorridos-en-grid.md

=== ENUNCIADO ===
  Cada celda contiene un tubo de uno de seis tipos. Devuelve si existe un
  camino de (0,0) a (m-1,n-1) siguiendo los tubos.

    1: izquierda-derecha     4: derecha-abajo
    2: arriba-abajo          5: izquierda-arriba
    3: izquierda-abajo       6: derecha-arriba

=== CUÁNDO RECONOCERLO ===
  - Cuadrícula + "¿existe camino?" -> BFS o DFS.
  - Lo que cambia respecto al BFS de siempre: los vecinos no son los cuatro
    de al lado, son los que el tubo permite.

=== IDEA ===
  Modelar cada tipo como el conjunto de direcciones que ofrece. Moverse de A a
  B exige DOS condiciones, no una:

    1. A tiene una salida hacia B
    2. B tiene una salida hacia A     <-- la que se olvida

  Con eso, es un BFS normal.

=== TRAZA ===
    Los seis tubos, dibujados:

      1: -----      2:   |       3: ---+     4: +---
                         |               |     |
                         |               |     |

      5:   |          6:   |
           |               |
         --+               +--

    grid = [[2, 4, 3],
            [6, 5, 2]]

      (0,0) tipo 2: arriba-abajo     salida hacia (1,0)
      (1,0) tipo 6: derecha-arriba   ofrece arriba -> conexión mutua, ok
      (1,0) -> (1,1)?  tipo 5 ofrece izquierda -> mutua, ok
      (1,1) -> (0,1)?  tipo 5 ofrece arriba, tipo 4 ofrece abajo -> mutua, ok
      (0,1) -> (0,2)?  tipo 4 ofrece derecha, tipo 3 ofrece izquierda -> ok
      (0,2) -> (1,2)?  tipo 3 ofrece abajo, tipo 2 ofrece arriba -> ok

      llegamos a (1,2) = destino  ->  True

    El caso que separa las soluciones correctas de las que solo miran el origen:

      grid = [[1, 2]]
      (0,0) tipo 1 ofrece derecha. Parece que se puede avanzar.
      (0,1) tipo 2 es vertical: NO ofrece izquierda.
      No hay conexión  ->  False

=== COMPLEJIDAD ===
  Tiempo:  O(m*n)
  Espacio: O(m*n)

=== TRAMPAS ===
  - Comprobar solo la salida del origen y no la del destino.
  - Un grid de 1x1: origen y destino coinciden, la respuesta es True.
  - Escribir el mapa de tipos con un signo cambiado. Vale la pena dibujarlo
    antes de teclearlo: es la fuente de error real de este problema.
"""

from collections import deque

def hasValidPath(grid: list[list[int]]) -> bool:
    """BFS donde las aristas dependen del tipo de tubo. Ver el encabezado."""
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
