"""
LeetCode: Maximum Number of Non-overlapping Palindrome Substrings
Dificultad: Hard
Patrón: DP sobre prefijos + acotar el espacio de decisiones
Link: https://leetcode.com/problems/maximum-number-of-non-overlapping-palindrome-substrings/
Doc: docs/patrones/dp-lineal.md

=== ENUNCIADO ===
  Elige el mayor número posible de subcadenas de s que sean palíndromos, de
  longitud al menos k, y que no se solapen entre sí.

    s = "abaccdbbd", k = 3  ->  2   ("aba" y "dbbd")

=== CUÁNDO RECONOCERLO ===
  - "máximo número de trozos que no se solapan": DP de prefijos.
  - "al menos k": la clave está en darse cuenta de que más largo nunca ayuda.

=== IDEA ===
  Observación que hace el problema tratable: si un palíndromo de longitud L > k+1
  sirve, quitarle una letra de cada extremo deja otro palíndromo, más corto, que
  también sirve y deja más espacio libre a la derecha. Por lo tanto basta con
  probar longitudes k y k+1 (dos, por la paridad).

    dp[i] = máximo de palíndromos usando los primeros i caracteres
    dp[i] = max( dp[i-1],
                 dp[i-k]   + 1  si s[i-k:i]   es palíndromo,
                 dp[i-k-1] + 1  si s[i-k-1:i] es palíndromo )

=== TRAZA ===
    s = "abaccdbbd",  k = 3

    índice   0 1 2 3 4 5 6 7 8
    letra    a b a c c d b b d

    i=3   s[0:3] = "aba"   palíndromo    dp[3] = dp[0] + 1 = 1
    i=4   s[1:4] = "bac"   no
          s[0:4] = "abac"  no            dp[4] = dp[3] = 1
    ...
    i=9   s[6:9] = "bbd"   no
          s[5:9] = "dbbd"  palíndromo    dp[9] = dp[5] + 1 = 2

    respuesta: dp[9] = 2      ->   "aba" [0..2] y "dbbd" [5..8]

  Por qué también hay que probar k+1:

    "dbbd" mide 4, no 3. Los palíndromos de centro par tienen longitud par,
    así que con k = 3 el primero que alcanza el mínimo mide 4.
    Probar solo k = 3 se pierde esta solución.

  Por qué no hace falta probar k+2 o más:

    [ x P P P P x ]   si esto es palíndromo de longitud k+2
      ^         ^     quitar los extremos deja
        [ P P P P ]   otro palíndromo, de longitud k, que cabe igual
                      y libera dos posiciones a la derecha

=== COMPLEJIDAD ===
  Tiempo:  O(n * k)   dos comprobaciones de palíndromo por posición
  Espacio: O(n)

=== TRAMPAS ===
  - Probar solo la longitud k y perder los palíndromos de paridad contraria.
  - Solapar: dp[i-k] ya excluye lo que ocupa el palíndromo elegido.
  - k mayor que la longitud de s: la respuesta es 0, no un error de índice.
"""

def maxPalindromes(s: str, k: int) -> int:
    """DP probando solo longitudes k y k+1. Ver el encabezado del archivo."""
    n = len(s)
    dp = [0] * (n + 1)
    
    # Helper simple para checkear palíndromo
    # Para mayor eficiencia con k grande, usar Manacher o precompute 2D,
    # pero como aquí checkeamos longitudes cortas fijas (k y k+1), es O(k) por paso.
    def is_palindrome(sub):
        return sub == sub[::-1]

    for i in range(1, n + 1):
        # Opción 1: No cerrar ningún palíndromo en i
        dp[i] = dp[i-1]
        
        # Opción 2: Intentar cerrar palindromo de longitud k
        if i >= k:
            sub_k = s[i-k : i]
            if is_palindrome(sub_k):
                dp[i] = max(dp[i], dp[i-k] + 1)
                
        # Opción 3: Intentar cerrar palindromo de longitud k+1
        if i >= k + 1:
            sub_k1 = s[i-(k+1) : i]
            if is_palindrome(sub_k1):
                dp[i] = max(dp[i], dp[i-(k+1)] + 1)
                
    return dp[n]
