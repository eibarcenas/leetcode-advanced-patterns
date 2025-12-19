"""
LeetCode: Find Good Days to Rob the Bank
Difficulty: Medium
Category: Arrays / Prefix Sum
Link: https://leetcode.com/problems/find-good-days-to-rob-the-bank/

Approach:
- Calculate 'non-increasing' length ending at each index going left-to-right.
- Calculate 'non-decreasing' length starting at each index going right-to-left.
- A day i is good if non_inc[i] >= time and non_dec[i] >= time.

Time Complexity: O(N)
Space Complexity: O(N)
"""

def goodDaysToRobBank(security: list[int], time: int) -> list[int]:
    """
    FIND GOOD DAYS TO ROB THE BANK (LeetCode)

    Objetivo:
      - Encontrar todos los días 'i' tales que:
        1. Hay 'time' días antes de 'i' donde la seguridad no aumenta (decrece o igual).
        2. Hay 'time' días después de 'i' donde la seguridad no disminuye (crece o igual).
        
    Estrategia:
      - Precalcular dos arreglos:
        1) left[i]: cuántos días consecutivos hacia atrás la seguridad ha decrecido/mantenido.
        2) right[i]: cuántos días consecutivos hacia adelante la seguridad crecerá/mantenido.
      - Para cada i, verificar si left[i] >= time y right[i] >= time.
    """
    n = len(security)
    if time == 0:
        return list(range(n))
    
    left = [0] * n
    right = [0] * n
    
    # Llenar left: compara con el anterior
    for i in range(1, n):
        if security[i] <= security[i-1]:
            left[i] = left[i-1] + 1
        else:
            left[i] = 0
            
    # Llenar right: compara con el siguiente (recorrido inverso)
    for i in range(n - 2, -1, -1):
        if security[i] <= security[i+1]:
            right[i] = right[i+1] + 1
        else:
            right[i] = 0
            
    result = []
    # Verificar condición para cada día, respetando los bordes
    for i in range(time, n - time):
        if left[i] >= time and right[i] >= time:
            result.append(i)
            
    return result
