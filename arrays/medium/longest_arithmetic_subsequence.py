"""
LeetCode: Longest Arithmetic Subsequence
Difficulty: Medium
Category: Arrays / DP
Link: https://leetcode.com/problems/longest-arithmetic-subsequence/

Approach:
- DP state: dp[i][diff] = length of arithmetic seq ending at i with difference 'diff'.
- Iterate pair (i, j) with j < i.
- diff = nums[i] - nums[j].
- dp[i][diff] = dp[j][diff] + 1.

Time Complexity: O(N^2)
Space Complexity: O(N^2)
"""

def longestArithSeqLength(nums: list[int]) -> int:
    """
    LONGEST ARITHMETIC SUBSEQUENCE (LeetCode)

    Objetivo:
      - Encontrar el largo de la subsucesión aritmética más larga.
      - Una subsucesión aritmética es aquella donde la diferencia entre elementos consecutivos es constante.

    Estrategia DP:
      - dp[i] será un diccionario (o hash map) donde:
        key: diferencia 'diff'
        value: longitud de la secuencia que termina en index 'i' con esa diferencia.
      - Para cada par (i, j) con j < i:
        diff = nums[i] - nums[j]
        dp[i][diff] = dp[j].get(diff, 1) + 1
      - La respuesta es el máximo valor encontrado en toda la estructura dp.
    """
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
