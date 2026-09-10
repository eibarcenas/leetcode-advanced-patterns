"""
LeetCode: Maximum Spending After Buying Items
Dificultad: Hard
Patrón: Greedy con montón (desigualdad de reordenamiento)
Link: https://leetcode.com/problems/maximum-spending-after-buying-items/
Doc: docs/patrones/montones.md

=== ENUNCIADO ===
  m tiendas, n artículos cada una, ordenados de mayor a menor precio. Solo se
  puede comprar el artículo de más a la DERECHA de cada tienda. Se compra uno
  por día; el artículo comprado el día d cuesta precio * d. Maximiza el gasto.

=== CUÁNDO RECONOCERLO ===
  - Multiplicadores fijos (1, 2, 3, ...) que hay que emparejar con valores.
  - "el mejor disponible" sobre un conjunto que cambia -> montón.

=== IDEA ===
  Por la desigualdad de reordenamiento, para maximizar la suma de productos hay
  que emparejar el multiplicador más grande con el valor más grande. Los días
  van en orden creciente, así que el día 1 (el peor multiplicador) debe gastarse
  en el artículo MÁS BARATO disponible.

  Montón mínimo con el artículo derecho de cada tienda. Cada día: sacar el más
  barato, sumar precio * día, y meter el que queda a su izquierda.

=== TRAZA ===
    values = [[8, 5, 2],
              [6, 4, 1],
              [9, 7, 3]]

    disponibles al inicio (el de más a la derecha de cada fila): 2, 1, 3

    día 1   saca 1   total += 1*1  = 1     entra el 4   disponibles: 2,4,3
    día 2   saca 2   total += 2*2  = 5     entra el 5   disponibles: 5,4,3
    día 3   saca 3   total += 3*3  = 14    entra el 7   disponibles: 5,4,7
    día 4   saca 4   total += 4*4  = 30    entra el 6   disponibles: 5,6,7
    día 5   saca 5   total += 5*5  = 55    entra el 8   disponibles: 8,6,7
    día 6   saca 6   total += 6*6  = 91    fila agotada disponibles: 8,7
    día 7   saca 7   total += 7*7  = 140   entra el 9   disponibles: 8,9
    día 8   saca 8   total += 8*8  = 204   fila agotada disponibles: 9
    día 9   saca 9   total += 9*9  = 285

    respuesta: 285

  Por qué el orden sale igual que ordenar todo:

    el más barato disponible en cada momento es el más barato global
    que aún no se ha comprado, porque cada fila ya viene ordenada.

      8 5 2        todos juntos y ordenados: 1 2 3 4 5 6 7 8 9
      6 4 1        multiplicadores:          1 2 3 4 5 6 7 8 9
      9 7 3

=== COMPLEJIDAD ===
  Tiempo:  O(m*n log m)   con el montón; O(m*n log(m*n)) ordenando todo
  Espacio: O(m)

=== TRAMPAS ===
  - Empezar por el artículo de la izquierda: la restricción es la derecha.
  - Empezar el contador de días en 0.
  - Creer que hay que elegir tienda: no, la restricción ya fija qué artículo
    de cada tienda está disponible.
"""

import heapq

def maxSpending(values: list[list[int]]) -> int:
    """Comprar siempre el más barato disponible. Ver el encabezado del archivo."""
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
