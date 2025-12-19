"""
LeetCode: Minimum Obstacle Removal to Reach Corner
Difficulty: Hard
Category: Matrix / BFS / Dijkstra
Link: https://leetcode.com/problems/minimum-obstacle-removal-to-reach-corner/

Approach:
- Grid graph. Edge weight is 1 if destination is obstacle (1), else 0.
- Find shortest path from (0,0) to (m-1, n-1).
- Use 0-1 BFS (Deque) or Dijkstra. Deque is O(V+E), Dijkstra is O(E log V).
- 0-1 BFS: If weight 0, push front. If weight 1, push back.

Time Complexity: O(M * N)
Space Complexity: O(M * N)
"""

from collections import deque

def minimumObstacles(grid: list[list[int]]) -> int:
    """
    MINIMUM OBSTACLE REMOVAL TO REACH CORNER (LeetCode)

    Objetivo:
      - Ir de (0,0) a (m-1, n-1) removiendo la mínima cantidad de obstáculos (1s).
      - Moverse a celdas vacias (0) cuesta 0.
      - Moverse a obstáculos (1) cuesta 1 (porque hay que removerlo).

    Estrategia 0-1 BFS:
      - Usar una deque.
      - Distancia inicial 0.
      - Al movernos a un vecino:
        - Si es 0: costo +0, agregar al FRENTE de la deque (prioridad máxima, sigue siendo el mismo 'nivel' de costo).
        - Si es 1: costo +1, agregar al FINAL de la deque.
      - Primer vez que llegamos al destino es la respuesta óptima.
    """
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
