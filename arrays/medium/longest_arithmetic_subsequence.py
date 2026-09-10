"""
LeetCode: Longest Arithmetic Subsequence
Dificultad: Medium
Patrón: DP de subsecuencias con estado de dos dimensiones
Link: https://leetcode.com/problems/longest-arithmetic-subsequence/
Doc: docs/patrones/dp-subsecuencias.md

=== ENUNCIADO ===
  Devuelve la longitud de la subsecuencia aritmética más larga de nums.
  Aritmética = la diferencia entre elementos consecutivos es constante.

    nums = [9,4,7,2,10]  ->  3   ([4,7,10], diferencia 3)

=== CUÁNDO RECONOCERLO ===
  - Subsecuencia, pero la compatibilidad entre dos elementos no depende solo
    de ellos: depende de la diferencia que se venía arrastrando.
  - Cuando el molde dp[i] no basta, el estado necesita una dimensión más.

=== IDEA ===
  dp[i][d] = longitud de la subsecuencia aritmética que termina en el índice i
             con diferencia d.

  Para cada par (j, i) con j < i:  d = nums[i] - nums[j]
                                   dp[i][d] = dp[j][d] + 1

  Si dp[j][d] no existía, el par (j, i) inaugura una secuencia de longitud 2.

=== TRAZA ===
    nums = [9, 4, 7, 2, 10]

    i=1 (4)   d = 4-9  = -5   dp[1][-5] = 2
    i=2 (7)   d = 7-9  = -2   dp[2][-2] = 2
              d = 7-4  =  3   dp[2][ 3] = 2
    i=3 (2)   d = 2-9  = -7   dp[3][-7] = 2
              d = 2-4  = -2   dp[3][-2] = 2
              d = 2-7  = -5   dp[3][-5] = 2
    i=4 (10)  d = 10-9 =  1   dp[4][ 1] = 2
              d = 10-4 =  6   dp[4][ 6] = 2
              d = 10-7 =  3   dp[4][ 3] = dp[2][3] + 1 = 3   <-- [4,7,10]
              d = 10-2 =  8   dp[4][ 8] = 2

    respuesta = 3

  Visto sobre el arreglo:

    9   4   7   2   10
        \___/       /
          +3       /
            \_____/
              +3

=== COMPLEJIDAD ===
  Tiempo:  O(n^2)
  Espacio: O(n^2) en el peor caso: cada i puede acumular n diferencias distintas

=== TRAMPAS ===
  - Usar una matriz para la segunda dimensión: las diferencias pueden ser
    negativas y dispersas. Un diccionario por posición es lo correcto.
  - Inicializar en 1 en vez de 2 al inaugurar una diferencia: dos elementos
    cualesquiera ya forman una secuencia aritmética.
  - Arreglos de longitud 1 o 2: la respuesta es la longitud, sin bucles.
"""

def longestArithSeqLength(nums: list[int]) -> int:
    """DP con estado (índice, diferencia). Ver el encabezado del archivo."""
    n = len(nums)
    if n <= 2:
        return n
        
    dp = [{} for _ in range(n)]
    max_len = 2
    
    for i in range(n):
        for j in range(i):
            diff = nums[i] - nums[j]
            
            # Si ya existía una secuencia terminando en j con esa diferencia, le sumamos 1
            # Si no, significa que (nums[j], nums[i]) forman una nueva secuencia de largo 2
            current_len = dp[j].get(diff, 1) + 1
            
            dp[i][diff] = current_len
            max_len = max(max_len, current_len)
            
    return max_len
