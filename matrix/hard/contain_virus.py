"""
LeetCode: Contain Virus
Dificultad: Hard
Patrón: Simulación por rondas + greedy + componentes conexas
Link: https://leetcode.com/problems/contain-virus/
Doc: docs/patrones/simulacion.md

=== ENUNCIADO ===
  Cuadrícula con 0 (sana) y 1 (infectada). Cada noche el virus se expande a
  las celdas sanas adyacentes. Cada día se amuralla UNA región: la que amenaza
  más celdas sanas. Devuelve el total de muros construidos hasta que ya no
  haya expansión posible.

=== CUÁNDO RECONOCERLO ===
  - El enunciado describe un proceso por rondas. No hay que encontrar una idea
    inteligente: hay que implementar el proceso sin desordenarse.
  - Cada ronda necesita componentes conexas -> BFS o DFS.

=== IDEA ===
  Tres fases por ronda, estrictamente separadas:

    1. ESCANEAR   encontrar todas las regiones y, para cada una:
                    - sus celdas
                    - el conjunto de celdas sanas que amenaza
                    - cuántos muros necesita (pares región-sana adyacentes)
    2. DECIDIR    elegir la de mayor número de celdas AMENAZADAS
    3. APLICAR    sumar sus muros, marcarla como contenida,
                  y expandir todas las demás

  Terminar cuando no quede ninguna región que amenace algo.

=== TRAZA ===
    isInfected = 1 1 1 0 0 0 0 0 0
                 1 0 1 0 1 1 1 1 1
                 1 1 1 0 0 0 0 0 0

    día 1
      región A: el anillo de la izquierda
                amenaza (1,1) por dentro y (0,3),(1,3),(2,3) por fuera
                -> 4 amenazadas, 7 muros
                   (el hueco (1,1) toca 4 celdas de virus: 4 muros para
                    una sola celda amenazada)
      región B: la franja de la derecha
                amenaza (1,3) y las filas 0 y 2 de las columnas 4..8
                -> 11 amenazadas, 11 muros

      B amenaza más  ->  se amuralla B, +11 muros
      A se expande a sus 4 celdas amenazadas

    día 2
      solo queda A, ya expandida hasta la columna 3
      amenaza (0,4) y (2,4)   -> 2 amenazadas, 2 muros
      se amuralla             -> +2 muros

    total: 11 + 2 = 13

  Diferencia entre "celdas amenazadas" y "muros":

      1 0        una celda de virus con dos vecinas sanas distintas
      0 .        -> 2 amenazadas, 2 muros

      1 1        dos celdas de virus tocando la MISMA celda sana
      0 .        -> 1 amenazada, 2 muros
       ^
       hacen falta dos muros para la misma celda

  El criterio de elección usa AMENAZADAS; el conteo del resultado usa MUROS.

=== COMPLEJIDAD ===
  Tiempo:  O((m*n)^2) en el peor caso: cada ronda cuesta O(m*n) y hay
           a lo más O(m*n) rondas
  Espacio: O(m*n)

=== TRAMPAS ===
  - Mezclar medición y aplicación dentro de la misma ronda: una región se
    expande sobre celdas que otra ya había reclamado y el conteo sale mal.
  - Confundir amenazadas con muros. Son números distintos y ambos se usan.
  - Marcar la región contenida con un valor que el escaneo siguiente vuelva a
    tratar como virus activo.
  - No parar cuando ninguna región amenaza nada: bucle infinito.
"""

def containVirus(isInfected: list[list[int]]) -> int:
    """Simulación por rondas: medir, elegir, aplicar. Ver el encabezado del archivo."""
    m, n = len(isInfected), len(isInfected[0])
    walls_built = 0
    
    def get_regions():
        visited = set()
        regions = []
        
        for r in range(m):
            for c in range(n):
                if isInfected[r][c] == 1 and (r, c) not in visited:
                    # Nueva región
                    region_cells = set()
                    threatened = set()
                    walls_needed = 0
                    
                    q = [(r, c)]
                    visited.add((r, c))
                    region_cells.add((r, c))
                    
                    idx = 0
                    while idx < len(q):
                        curr_r, curr_c = q[idx]
                        idx += 1
                        
                        for dr, dc in [(0, 1), (0, -1), (1, 0), (-1, 0)]:
                            nr, nc = curr_r + dr, curr_c + dc
                            
                            if 0 <= nr < m and 0 <= nc < n:
                                if isInfected[nr][nc] == 1:
                                    if (nr, nc) not in visited:
                                        visited.add((nr, nc))
                                        region_cells.add((nr, nc))
                                        q.append((nr, nc))
                                elif isInfected[nr][nc] == 0:
                                    # Frontera con sana
                                    threatened.add((nr, nc))
                                    walls_needed += 1
                    
                    regions.append({
                        'cells': region_cells,
                        'threatened': threatened,
                        'walls': walls_needed
                    })
        return regions

    while True:
        regions = get_regions()
        if not regions:
            break
            
        # Elegir la región más peligrosa (mayor len(threatened))
        # Desempate irrelevante si es igual, tomamos cualquiera
        target_idx = -1
        max_threats = -1
        
        for i, reg in enumerate(regions):
            if len(reg['threatened']) > max_threats:
                max_threats = len(reg['threatened'])
                target_idx = i
        
        if max_threats == 0:
            break
            
        # Contener la elegida
        walls_built += regions[target_idx]['walls']
        
        # Marcar como contenida (por ejemplo, valor 2 o -1 para no procesar más)
        for r, c in regions[target_idx]['cells']:
            isInfected[r][c] = 2  # 2 = Contenido
            
        # Expandir las otras
        for i, reg in enumerate(regions):
            if i != target_idx:
                for r, c in reg['threatened']:
                    isInfected[r][c] = 1
                    
    return walls_built
