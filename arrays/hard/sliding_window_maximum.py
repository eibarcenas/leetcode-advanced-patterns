"""
LeetCode: Sliding Window Maximum
Difficulty: Hard
Category: Arrays / Monotonic Queue
Link: https://leetcode.com/problems/sliding-window-maximum/

Approach:
- Use a Deque (Double-ended queue) to store indices.
- Maintain indices in decreasing order of their values in 'nums'.
- Front of deque is always the max for current window.
- Remove indices that fall out of window.

Time Complexity: O(N)
Space Complexity: O(K)
"""

from collections import deque

def maxSlidingWindow(nums: list[int], k: int) -> list[int]:
    """
    SLIDING WINDOW MAXIMUM (LeetCode)

    Objetivo:
      - Encontrar el máximo valor en cada ventana deslizante de tamaño k.

    Estrategia Monotonic Queue (Deque):
      - Queremos mantener en la deque índices candidatos a ser el máximo.
      - Invariante: Los valores correspondientes a los índices en la deque deben estar en ORDEN DESCENDENTE.
        deque = [idx_grande, idx_medio, idx_chico, ...]
        nums[idx_grande] >= nums[idx_medio] >= ...
      - Al mover la ventana (avanzar i):
        1. Eliminar índices fuera de rango (i - k).
        2. Eliminar de la cola (por atrás) todos los elementos menores que nums[i],
           porque nums[i] es más reciente y más grande, así que los anteriores nunca serán máximo.
        3. Agregar i a la cola.
        4. El máximo de la ventana actual es nums[deque[0]].
    """
    q = deque()
    res = []
    
    for i, n in enumerate(nums):
        # 1. Eliminar elementos menores que el actual desde atrás
        total_removed = 0
        while q and nums[q[-1]] < n:
            q.pop()
            
        # 2. Agregar índice actual
        q.append(i)
        
        # 3. Eliminar si el índice mayor (frente) ya salió de la ventana
        # La ventana va de [i - k + 1, i]
        if q[0] < i - k + 1:
            q.popleft()
            
        # 4. Agregar al resultado si ya formamos al menos una ventana
        if i >= k - 1:
            res.append(nums[q[0]])
            
    return res
