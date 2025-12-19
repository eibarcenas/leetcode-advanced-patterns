"""
LeetCode: Maximum Spending After Buying Items
Difficulty: Hard
Category: Matrix / Greedy / Heap
Link: https://leetcode.com/problems/maximum-spending-after-buying-items/

Approach:
- We have 'm' shops, each with 'n' items sorted non-decreasingly? No, check problem.
- Problem 2931: Items in each shop are distinct prices. We buy one item per day.
- Cost = price * day. We want to MAXIMIZE cost.
- Strategy: By rearrangement inequality, we want to multiply largest prices with largest days.
- Since we can buy from ANY shop (rightmost item), and we want to leave the LARGEST items for the END (days MN, MN-1...), we should behave "reverse greedy".
- BUT day counters are fixed 1, 2...
- Equivalent Logic: On Day 1 (smallest multiplier), we must pick the item we care about least (Smallest available).
- On Day k, we pick the smallest item currently available on the right fringes.
- Wait. Is the input sorted? Input: `values[i][j]` is price. Buying "rightmost" means `values[i][-1]`.
- We use a Min-Heap of the current available items (rightmost of each row).
- Each step (day d=1..MN), pop min price, add `price * d` to total.

Time Complexity: O(MN * log(M))
Space Complexity: O(M)
"""

import heapq

def maxSpending(values: list[list[int]]) -> int:
    """
    MAXIMUM SPENDING AFTER BUYING ITEMS (LeetCode)

    Objetivo:
      - Comprar todos los ítems, uno por día.
      - Costo = precio * día.
      - Maximizar el costo total.
      - Restricción: Solo se puede comprar el ítem más a la DERECHA de cada tienda.

    Estrategia Greedy:
      - Tenemos días d = 1, 2, ..., M*N.
      - Queremos asignar los precios pequeños a los días pequeños y los precios grandes a los días grandes.
      - Para lograr esto: En el día 1, debemos comprar el ítem MÁS PEQUEÑO disponible entre todas las opciones permitidas.
      - ¿Por qué? Porque si compramos uno grande el día 1, lo "gastamos" con un multiplicador bajo. Mejor guardarlo para un día futuro (multiplicador alto).
      - Entonces: mantendremos un Min-Heap con los elementos disponibles (los últimos de cada fila).
      - Repetimos d = 1 hasta MN:
        1. Sacar mínimo del heap.
        2. Sumar costo (min * d).
        3. Si quedan elementos en esa fila, agregar el siguiente al heap.
    """
    m = len(values)
    n = len(values[0])
    
    # Heap guarda: (precio, indice_fila, indice_columna)
    min_heap = []
    
    # Inicializar con el último elemento de cada fila
    for r in range(m):
        price = values[r][n-1]
        heapq.heappush(min_heap, (price, r, n-1))
        
    total = 0
    
    # Iterar todos los días
    for d in range(1, m * n + 1):
        price, r, c = heapq.heappop(min_heap)
        total += price * d
        
        # Si quedan elementos en esa fila, meter el siguiente (hacia la izquierda)
        if c > 0:
            next_price = values[r][c-1]
            heapq.heappush(min_heap, (next_price, r, c-1))
            
    return total
