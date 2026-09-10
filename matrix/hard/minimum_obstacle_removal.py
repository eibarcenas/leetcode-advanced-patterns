"""
LeetCode: Minimum Obstacle Removal to Reach Corner
Dificultad: Hard
Patrón: BFS 0-1 (Dijkstra sin logaritmo)
Link: https://leetcode.com/problems/minimum-obstacle-removal-to-reach-corner/
Doc: docs/patrones/dijkstra-en-grid.md

=== ENUNCIADO ===
  Cuadrícula con 0 (libre) y 1 (obstáculo). Puedes moverte en las 4 direcciones
  y quitar obstáculos. Devuelve el mínimo de obstáculos a quitar para ir de
  (0,0) a (m-1, n-1).

=== CUÁNDO RECONOCERLO ===
  - Camino mínimo, pero moverse cuesta distinto según la celda destino.
  - Los costos son solo 0 y 1: eso es la firma del BFS 0-1.

=== IDEA ===
  Entrar a una celda cuesta el valor de esa celda: 0 o 1. Un BFS normal no
  sirve porque optimiza número de pasos, no costo.

  Con costos 0/1 basta una deque en vez de un montón:

    arista de costo 0  ->  appendleft   (mismo nivel de costo, se atiende ya)
    arista de costo 1  ->  append       (siguiente nivel, al fondo)

  La deque queda ordenada por costo con a lo más dos valores distintos, que es
  justo lo que hacía el montón, pero en O(1).

=== TRAZA ===
    grid = 0 1 1
           1 1 0
           1 1 0

    distancias finales:
           0 1 2
           1 2 2
           2 3 2

    el camino barato:  (0,0) -> (0,1) -> (0,2) -> (1,2) -> (2,2)
                                 +1       +1       +0       +0    = 2

    respuesta: 2

  Por qué el BFS normal falla:

    S 1 1 1        BFS toma el camino con MENOS CELDAS:
    0 0 0 1          S -> derecha x3 -> abajo        costo 3
    1 1 0 E        el camino barato da la vuelta:
                     S -> abajo -> derecha x2 ...    costo 1

  La deque, por dentro:

      frente                            fondo
        |                                 |
      [ d  d  d | d+1  d+1  d+1 ]
        \______/  \______________/
        costo d       costo d+1

=== COMPLEJIDAD ===
  Tiempo:  O(m*n)   sin logaritmo
  Espacio: O(m*n)

=== TRAMPAS ===
  - Marcar celdas como visitadas de forma definitiva al encolarlas. Aquí una
    distancia se puede mejorar; lo que se compara es dist, no un conjunto.
  - Usar un montón sin el descarte de copias obsoletas.
  - Contar el costo de la celda de origen. El enunciado garantiza que es 0.
"""

from collections import deque

def minimumObstacles(grid: list[list[int]]) -> int:
    """BFS 0-1 con deque: 0 al frente, 1 al fondo. Ver el encabezado del archivo."""
    m, n = len(grid), len(grid[0])
    dist = [[float('inf')] * n for _ in range(m)]
    dist[0][0] = 0
    
    # (r, c)
    q = deque([(0, 0)])
    
    dirs = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    
    while q:
        r, c = q.popleft()
        
        if r == m - 1 and c == n - 1:
            return dist[r][c]
            
        current_dist = dist[r][c]
        
        for dr, dc in dirs:
            nr, nc = r + dr, c + dc
            
            if 0 <= nr < m and 0 <= nc < n:
                weight = grid[nr][nc]
                new_dist = current_dist + weight
                
                if new_dist < dist[nr][nc]:
                    dist[nr][nc] = new_dist
                    if weight == 0:
                        q.appendleft((nr, nc))
                    else:
                        q.append((nr, nc))
                        
    return -1
