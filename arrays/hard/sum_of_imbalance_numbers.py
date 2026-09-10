"""
LeetCode: Sum of Imbalance Numbers of All Subarrays
Dificultad: Hard
Patrón: Mantener un invariante al expandir, en vez de recalcular
Link: https://leetcode.com/problems/sum-of-imbalance-numbers-of-all-subarrays/
Doc: docs/patrones/hash-y-diseno.md

=== ENUNCIADO ===
  El "desbalance" de un arreglo es, tras ordenarlo, cuántos pares de vecinos
  se llevan más de 1. Devuelve la suma del desbalance de TODOS los subarreglos.

    [2,3,1,4]  ->  3

=== CUÁNDO RECONOCERLO ===
  - "de todos los subarreglos": O(n^2) subarreglos, así que cada uno debe
    costar O(1) amortizado.
  - Ordenar cada subarreglo sería O(n^3 log n): descartado de entrada.

=== IDEA ===
  El desbalance no necesita el arreglo ordenado: es el número de "bloques" de
  valores consecutivos presentes, menos uno.

    valores presentes {1,2,4,5,9}   bloques: [1,2] [4,5] [9]   ->  3 - 1 = 2

  Fijar el inicio i y expandir el final j. Al insertar un valor nuevo x:

    +1   x abre un bloque nuevo
    -1   si x-1 ya estaba: se pega al bloque de abajo
    -1   si x+1 ya estaba: se pega al de arriba (y fusiona los dos)

  Un valor repetido no cambia nada: ya estaba.

=== TRAZA ===
    nums = [1, 3, 3, 3, 5],  inicio i = 0

    j=1  llega 3   nuevo: +1
                   2 no está, 4 no está
                   desbalance = 1        {1,3}      total = 1
    j=2  llega 3   repetido, sin cambio
                   desbalance = 1        {1,3}      total = 2
    j=3  llega 3   repetido
                   desbalance = 1        {1,3}      total = 3
    j=4  llega 5   nuevo: +1
                   4 no está, 6 no está
                   desbalance = 2        {1,3,5}    total = 5

    ... y así para i = 1, 2, 3, 4.   Suma final = 8

  El efecto de fusión, que es lo que hay que ver:

    presentes {1, 3}      bloques [1] [3]        desbalance 1
    llega el 2:
      +1 por abrir bloque
      -1 porque está el 1
      -1 porque está el 3
    presentes {1,2,3}     bloques [1,2,3]        desbalance 0

=== COMPLEJIDAD ===
  Tiempo:  O(n^2)   n inicios por n expansiones, cada paso O(1)
  Espacio: O(n)     el conjunto de valores presentes

=== TRAMPAS ===
  - Contar los repetidos: solo los valores nuevos mueven el desbalance.
  - Sumar el desbalance del subarreglo de un solo elemento (siempre es 0).
  - Reiniciar el conjunto al cambiar de i, y olvidar meter nums[i] en él.
"""

def sumImbalanceNumbers(nums: list[int]) -> int:
    """Mantener el desbalance al insertar, sin reordenar. Ver el encabezado."""
    n = len(nums)
    total_imbalance = 0
    
    for i in range(n):
        seen = set()
        current_imbalance = 0
        
        # Agregamos el primer elemento (i)
        # Un solo elemento siempre tiene imbalance 0
        seen.add(nums[i])
        
        for j in range(i + 1, n):
            val = nums[j]
            
            if val not in seen:
                # Al insertar un valor nuevo, asumimos que crea un hueco (incrementa imbalance)
                # a menos que llene huecos existentes.
                current_imbalance += 1
                
                if (val - 1) in seen:
                    current_imbalance -= 1
                
                if (val + 1) in seen:
                    current_imbalance -= 1
                
                seen.add(val)
            
            total_imbalance += current_imbalance
            
    return total_imbalance
