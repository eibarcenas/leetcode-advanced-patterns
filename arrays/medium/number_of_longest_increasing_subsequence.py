"""
LeetCode: Number of Longest Increasing Subsequence
Dificultad: Medium
Patrón: DP de subsecuencias + conteo
Link: https://leetcode.com/problems/number-of-longest-increasing-subsequence/
Doc: docs/patrones/dp-subsecuencias.md

=== ENUNCIADO ===
  Devuelve CUÁNTAS subsecuencias estrictamente crecientes de longitud máxima
  hay en nums. No la longitud: la cantidad.

    nums = [1,3,5,4,7]  ->  2   ([1,3,5,7] y [1,3,4,7])

=== CUÁNDO RECONOCERLO ===
  - Es LIS, pero pide contar. Cualquier problema de "cuántas formas óptimas"
    lleva un segundo arreglo en paralelo al de la DP.

=== IDEA ===
  Dos arreglos que se llenan a la vez:

    largo[i] = longitud de la mejor subsecuencia creciente que termina en i
    cuenta[i] = cuántas subsecuencias distintas logran esa longitud

  Al comparar j < i con nums[j] < nums[i]:

    largo[j] + 1 >  largo[i]   encontré una MEJOR
                               largo[i]  = largo[j] + 1
                               cuenta[i] = cuenta[j]      <-- REEMPLAZAR

    largo[j] + 1 == largo[i]   encontré otra IGUAL de buena
                               cuenta[i] += cuenta[j]     <-- SUMAR

  La respuesta es la suma de cuenta[i] sobre los i con largo[i] máximo.

=== TRAZA ===
    nums = [1, 3, 5, 4, 7]

    i=0 (1)   largo=1  cuenta=1
    i=1 (3)   j=0: 1+1 > 1        largo=2  cuenta=1
    i=2 (5)   j=0: 2 ; j=1: 3     largo=3  cuenta=1        [1,3,5]
    i=3 (4)   j=0: 2 ; j=1: 3     largo=3  cuenta=1        [1,3,4]
    i=4 (7)   j=2: largo=4, cuenta=cuenta[2]=1     REEMPLAZA
              j=3: 3+1 == 4, cuenta += cuenta[3]   SUMA -> 2

    largo  = [1, 2, 3, 3, 4]
    cuenta = [1, 1, 1, 1, 2]
                             ^ único con largo máximo 4

    respuesta = 2

  El caso que separa reemplazar de sumar:

    nums = [2,2,2,2,2]   ninguna pareja es creciente
    largo  = [1,1,1,1,1]
    cuenta = [1,1,1,1,1]
    respuesta = 5, no 1

=== COMPLEJIDAD ===
  Tiempo:  O(n^2)
  Espacio: O(n)

=== TRAMPAS ===
  - Sumar cuando había que reemplazar. Es el bug clásico y produce números
    inflados que solo se notan en casos con varias LIS.
  - Devolver el número de índices con largo máximo en vez de la suma de sus
    contadores.
  - Usar <= en vez de < : el enunciado dice ESTRICTAMENTE creciente.
"""

def findNumberOfLIS(nums: list[int]) -> int:
    """LIS con contador en paralelo. Ver el encabezado del archivo."""
    if not nums:
        return 0
        
    n = len(nums)
    lengths = [1] * n
    counts = [1] * n
    
    for i in range(n):
        for j in range(i):
            if nums[j] < nums[i]:
                if lengths[j] + 1 > lengths[i]:
                    lengths[i] = lengths[j] + 1
                    counts[i] = counts[j]
                elif lengths[j] + 1 == lengths[i]:
                    counts[i] += counts[j]
                    
    max_len = max(lengths) if lengths else 0
    ans = 0
    
    for i in range(n):
        if lengths[i] == max_len:
            ans += counts[i]
            
    return ans
