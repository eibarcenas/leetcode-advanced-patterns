"""
LeetCode: Number of Longest Increasing Subsequence
Difficulty: Medium
Category: Arrays / DP
Link: https://leetcode.com/problems/number-of-longest-increasing-subsequence/

Approach:
- Keep two arrays: lengths[i] and counts[i].
- lengths[i]: Length of LIS ending at i.
- counts[i]: Number of LIS of length lengths[i] ending at i.
- Integrate sums when max length is updated or matched.

Time Complexity: O(N^2)
Space Complexity: O(N)
"""

def findNumberOfLIS(nums: list[int]) -> int:
    """
    NUMBER OF LONGEST INCREASING SUBSEQUENCE (LeetCode)

    Objetivo:
      - No solo encontrar el largo de la LIS, sino CONTAR cuántas LIS de ese largo máximo existen.

    Estrategia DP:
      - lengths[i]: largo de la LIS más larga que termina en nums[i].
      - counts[i]: número de formas de alcanzar ese largo terminando en nums[i].
      - Inicialmente todos lengths[i] = 1, counts[i] = 1.
      - Para cada j < i:
        Si nums[j] < nums[i]:
          1. Si lengths[j] + 1 > lengths[i]: Encontramos una LIS más larga.
             Actualizamos lengths[i] = lengths[j] + 1
             Reseteamos counts[i] = counts[j]
          2. Si lengths[j] + 1 == lengths[i]: Encontramos OTRO camino de la misma longitud máxima.
             Sumamos counts[i] += counts[j]
    """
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
