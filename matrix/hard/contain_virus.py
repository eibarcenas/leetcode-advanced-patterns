"""
LeetCode: Contain Virus
Difficulty: Hard
Category: Matrix / Simulation
Link: https://leetcode.com/problems/contain-virus/

Approach:
- Determine connected components of virus (1s).
- For each component, calculate:
  - 'Threat': Set of uninfected cells (0s) it will infect next.
  - 'Walls needed': Perimeter shared with uninfected cells.
- Greedy: Choose the component that threatens the MOST uninfected cells.
- Build walls around it (add walls to result, turn component to -1 'contained').
- Spread other components to their threatened cells.
- Repeat until no threats.

Time Complexity: O(M*N * SimulationSteps)
Space Complexity: O(M * N)
"""

def containVirus(isInfected: list[list[int]]) -> int:
    """
    CONTAIN VIRUS (LeetCode)

    Objetivo:
      - Construir muros para detener la expansión del virus.
      - Cada día:
        1. Identificar regiones de virus conectadas.
        2. Calcular a cuántas celdas sanas amenaza cada región (frontera).
        3. Elegir la región que amenaza MÁS celdas sanas y ponerle muros (se vuelve "contenida").
        4. Las otras regiones se expanden a sus celdas amenazadas.
      - Retornar cantidad total de muros usados.

    Estrategia:
      - Simulación paso a paso con BFS/DFS para encontrar componentes y calcular fronteras.
    """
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
