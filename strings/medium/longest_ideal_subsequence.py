"""
LeetCode: Longest Ideal Subsequence
Dificultad: Medium
Patrón: DP de subsecuencias con estado comprimido
Link: https://leetcode.com/problems/longest-ideal-subsequence/
Doc: docs/patrones/dp-subsecuencias.md

=== ENUNCIADO ===
  Una subsecuencia es ideal si letras adyacentes difieren en a lo sumo k
  posiciones del abecedario. Devuelve la longitud de la más larga.

    s = "acfgbd", k = 2  ->  4   ("acbd")

=== CUÁNDO RECONOCERLO ===
  - La palabra "subsecuencia": se pueden saltar caracteres.
  - La compatibilidad depende del VALOR (la letra), no de la posición.
  - El alfabeto está acotado: 26. Esa cota es la invitación a comprimir.

=== IDEA ===
  El molde de siempre es dp[i] = "la mejor que termina en el índice i", O(n^2).
  Aquí no hace falta el índice: dos posiciones con la misma letra son
  intercambiables, así que basta con dp[letra].

    mejor[c] = longitud de la mejor subsecuencia ideal que termina en la letra c

  Por cada letra x de s:  mejor[x] = 1 + max(mejor[c]) para c en [x-k, x+k]

=== TRAZA ===
    s = "acfgbd",  k = 2

    abecedario:   a  b  c  d  e  f  g ...
    índice:       0  1  2  3  4  5  6

    'a' (0)  rango [0,2]   max = 0     mejor[a] = 1
    'c' (2)  rango [0,4]   max = 1     mejor[c] = 2      (a c)
    'f' (5)  rango [3,7]   max = 0     mejor[f] = 1
    'g' (6)  rango [4,8]   max = 1     mejor[g] = 2      (f g)
    'b' (1)  rango [0,3]   max = 2     mejor[b] = 3      (a c b)
    'd' (3)  rango [1,5]   max = 3     mejor[d] = 4      (a c b d)

    respuesta = max(mejor) = 4

  La ventana sobre el abecedario, no sobre la cadena:

      a  b  c  d  e  f  g  h ...
            [  ^  ]
               x = 'd', k = 1    solo se consultan 2k+1 letras

=== COMPLEJIDAD ===
  Tiempo:  O(n * 26)  frente al O(n^2) del molde con índices
  Espacio: O(26) = O(1)

=== TRAMPAS ===
  - Recortar el rango a [0, 25]. Con 'a' y k = 5 el límite inferior es -5.
  - k = 0 no significa "cualquier letra": significa solo la misma letra.
  - Devolver mejor[última letra] en vez de max(mejor).
"""

def longestIdealString(s: str, k: int) -> int:
    """DP indexada por letra, no por posición. Ver el encabezado del archivo."""
    dp = [0] * 26
    
    for char in s:
        curr = ord(char) - ord('a')
        longest = 0
        
        # Buscar el mejor previo en el rango permitido [curr-k, curr+k]
        lower = max(0, curr - k)
        upper = min(25, curr + k)
        
        for prev in range(lower, upper + 1):
            longest = max(longest, dp[prev])
            
        dp[curr] = longest + 1
        
    return max(dp)
