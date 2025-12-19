"""
LeetCode: Word Break
Difficulty: Medium
Category: Strings / DP
Link: https://leetcode.com/problems/word-break/

Approach:
- DP state: dp[i] is True if s[:i] can be segmented into dictionary words.
- dp[0] = True (base).
- For i in 1..n, for j in 0..i: if dp[j] and s[j:i] in dict, then dp[i] = True.

Time Complexity: O(N^2) (or O(N^2 * K) depending on slicing/hashing)
Space Complexity: O(N)
"""

def wordBreak(s: str, wordDict: list[str]) -> bool:
    """
    WORD BREAK (LeetCode)

    Objetivo:
      - Determinar si el string 's' puede ser segmentado en palabras que existan en 'wordDict'.

    Estrategia DP:
      - dp[i] = True si el prefijo s[0...i-1] (longitud i) se puede formar.
      - dp[0] = True (string vacío se puede formar trivialmente).
      - Para calcular dp[i]:
        - Intentamos cortar en j < i.
        - Si dp[j] es True (el prefijo hasta j es válido) Y la parte restante s[j:i] está en el diccionario...
        - Entonces dp[i] es True.
    """
    word_set = set(wordDict)
    n = len(s)
    dp = [False] * (n + 1)
    dp[0] = True
    
    for i in range(1, n + 1):
        for j in range(i):
            if dp[j] and s[j:i] in word_set:
                dp[i] = True
                break
                
    return dp[n]
