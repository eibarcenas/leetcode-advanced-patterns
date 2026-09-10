"""
LeetCode: Sliding Window Maximum
Dificultad: Hard
Patrón: Cola monótona
Link: https://leetcode.com/problems/sliding-window-maximum/
Doc: docs/patrones/cola-monotona.md

=== ENUNCIADO ===
  Devuelve el máximo de cada ventana de tamaño k al recorrer nums.

    nums = [1,3,-1,-3,5,3,6,7], k = 3  ->  [3,3,5,5,6,7]

=== CUÁNDO RECONOCERLO ===
  - Máximo (o mínimo) sobre una ventana que se mueve.
  - Una ventana deslizante normal no sirve: al salir el máximo, recalcularlo
    cuesta O(k) y la solución se vuelve O(n*k).

=== IDEA ===
  Guardar en una deque los ÍNDICES de los candidatos a máximo, manteniendo sus
  valores en orden decreciente. Si llega x y en la cola hay un y <= x más
  viejo, ese y está muerto: x es mayor y sobrevive más, así que y nunca volverá
  a ser máximo. Se descarta para siempre.

  El frente de la deque es siempre el máximo de la ventana actual.

=== TRAZA ===
    nums = [1, 3, -1, -3, 5, 3, 6, 7],  k = 3

    i=0  n=1    nada que podar          cola=[0]                ventana incompleta
    i=1  n=3    1 < 3, muere el 0       cola=[1]                ventana incompleta
    i=2  n=-1   se queda                cola=[1,2]   max=3      -> 3
    i=3  n=-3   se queda                cola=[1,2,3] max=3      -> 3
    i=4  n=5    -3,-1,3 < 5, mueren     cola=[4]     max=5      -> 5
    i=5  n=3    se queda                cola=[4,5]   max=5      -> 5
    i=6  n=6    3 y 5 < 6, mueren       cola=[6]     max=6      -> 6
    i=7  n=7    6 < 7, muere            cola=[7]     max=7      -> 7

    resultado: [3, 3, 5, 5, 6, 7]

  Sobre el arreglo:

     idx    0    1    2    3    4    5    6    7
     val    1    3   -1   -3    5    3    6    7
          [-------- ]                              max = 3
               [--------- ]                        max = 3
                    [--------- ]                   max = 5
                         [--------- ]              max = 5
                              [--------- ]         max = 6
                                   [--------- ]    max = 7

  La cola por dentro:

       frente (el máximo)                    atrás (el más nuevo)
         |                                        |
       [ 9 ......... 7 ......... 6 ......... 2 ]
         |------- estrictamente decreciente ------|

       se saca por aquí                  se poda y se empuja por aquí
       cuando el índice expira

=== COMPLEJIDAD ===
  Tiempo:  O(n)   cada índice entra una vez y sale a lo más una vez
  Espacio: O(k)

=== TRAMPAS ===
  - Guardar valores en vez de índices: sin el índice no se sabe si expiró.
  - Leer el frente antes de expirarlo: devuelve un máximo que ya salió.
  - Empezar a registrar respuestas antes de que la ventana tenga k elementos.
  - Usar <= al podar en problemas de conteo con duplicados. Aquí, con < , los
    empates sobreviven y eso es lo correcto.
"""

from collections import deque

def maxSlidingWindow(nums: list[int], k: int) -> list[int]:
    """Cola monótona decreciente de índices. Ver el encabezado del archivo."""
    q = deque()
    res = []
    
    for i, n in enumerate(nums):
        # 1. Eliminar elementos menores que el actual desde atrás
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
