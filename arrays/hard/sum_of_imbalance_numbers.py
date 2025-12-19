"""
LeetCode: Sum of Imbalance Numbers of All Subarrays
Difficulty: Hard
Category: Arrays / Math
Link: https://leetcode.com/problems/sum-of-imbalance-numbers-of-all-subarrays/

Approach:
- Imbalance: number of gaps > 1 in sorted subarray.
- Instead of sorting every subarray, iter O(N^2).
- Maintain a set/visited array to count gaps dynamically as we expand the subarray.
- Optimization: Contribution technique can be O(N), but O(N^2) is simpler and acceptable for N=1000.

Time Complexity: O(N^2)
Space Complexity: O(N)
"""

def sumImbalanceNumbers(nums: list[int]) -> int:
    """
    SUM OF IMBALANCE NUMBERS OF ALL SUBARRAYS (LeetCode)

    Definición de 'imbalance':
      - En un subarray ordenado s arr[0] <= arr[1] <= ... <= arr[k],
      - El imbalance es la cantidad de índices i tal que arr[i+1] - arr[i] > 1.
      - Básicamente, cuenta cuántos "huecos" hay en la secuencia de números presentes.

    Estrategia O(N^2):
      - Fijar el inicio del subarray en 'i'.
      - Expandir el final 'j' de i a n-1.
      - Mantener un registro de los números presentes en el rango [i, j].
      - Al agregar un número nuevo 'x':
        - Si 'x' ya estaba, el imbalance no cambia (o requiere cuidado si contamos repeticiones, pero la definición se basa en valores únicos ordenados).
        - Si 'x' es nuevo:
          - Aumenta el imbalance en 1 (crea un nuevo "bloque").
          - Si 'x-1' existe, conectamos con el bloque inferior -> disminuye imbalance en 1.
          - Si 'x+1' existe, conectamos con el bloque superior -> disminuye imbalance en 1.
      - Sumar el imbalance actual al total.
    """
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
