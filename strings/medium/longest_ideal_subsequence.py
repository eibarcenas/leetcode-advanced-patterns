"""
LeetCode: Longest Ideal Subsequence
Difficulty: Medium
Category: Strings / DP
Link: https://leetcode.com/problems/longest-ideal-subsequence/

Approach:
- DP state: dp[c] = longest ideal subsequence ending with char 'c'.
- Iterate through string. For current char 'curr', update dp[curr].
- dp[curr] = max(dp[prev] for prev in valid_range) + 1.
- Valid range is [curr - k, curr + k].

Time Complexity: O(N * 26)
Space Complexity: O(26) -> O(1)
"""

def longestIdealString(s: str, k: int) -> int:
    """
    LONGEST IDEAL SUBSEQUENCE (LeetCode)

    Definición:
      - Una subsucesión es ideal si la diferencia absoluta en el orden alfabético
        de cada par de caracteres adyacentes <= k.

    Estrategia DP:
      - dp[i] guardará el largo de la subsucesión ideal más larga que termina
        con la letra que corresponde al índice i (0='a', 25='z').
      - Al leer un caracter 'c' del string:
        - Miramos en dp qué longitudes tenemos para caracteres 'prev'
          tales que abs(ord(c) - ord(prev)) <= k.
        - Tomamos el máximo de esos y le sumamos 1 (agregamos 'c').
      - Actualizamos dp[c].
    """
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
