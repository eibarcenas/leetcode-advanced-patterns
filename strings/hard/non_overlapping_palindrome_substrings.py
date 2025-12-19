"""
LeetCode: Maximum Number of Non-overlapping Palindrome Substrings
Difficulty: Hard
Category: Strings / DP
Link: https://leetcode.com/problems/maximum-number-of-non-overlapping-palindrome-substrings/

Approach:
- We need palindromes of length >= k.
- Precompute or check palindromes on the fly using center expansion.
- DP[i] = max count using s[0...i-1].
- Transitions:
  - Skip char i: dp[i] = dp[i-1]
  - Pick palindrome ending at i: check if s[j:i] is palindrome (len >= k). dp[i] = max(dp[i], dp[j] + 1).
- Optimization: Only need to check palindromes of length k and k+1. Any longer palindrome contains a smaller one? Yes, usually.
  (Actually, if we just check lengths k and k+1 ending at i, it's sufficient for greedy/DP logic to maximize count).

Time Complexity: O(N*K)
Space Complexity: O(N)
"""

def maxPalindromes(s: str, k: int) -> int:
    """
    MAXIMUM NUMBER OF NON-OVERLAPPING PALINDROME SUBSTRINGS (LeetCode)

    Objetivo:
      - Encontrar la mayor cantidad de substrings palíndromos disjuntos de longitud >= k.

    Estrategia e Intuición:
      - Para maximizar la cantidad, nos conviene tomar los palíndromos MÁS CORTOS posibles (de longitud k o k+1).
      - No tiene sentido tomar uno de longitud k+2 si con uno de k ya cumplimos y dejamos espacio para más.
      - DP[i]: máximo número de palíndromos encontrados hasta el índice i.
      - En cada posición 'i', verificamos si podemos formar un palíndromo que termine en 'i' de longitud:
        1. k (s[i-k+1 ... i])
        2. k+1 (s[i-k ... i])
      - Si es palíndromo, dp[i] = max(dp[i], dp[prev_start] + 1).
    """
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
