"""
LeetCode: Partition String Into Substrings With Values at Most K
Difficulty: Medium
Category: Strings / DP / Greedy
Link: https://leetcode.com/problems/partition-string-into-substrings-with-values-at-most-k/

Approach:
- We want minimum partition.
- Greedy approach: always try to take the longest possible substring starting from current position that is <= k.
- If we can't take even 1 digit (greater than k or creates leading zero constraint if applicable), return -1.
- Note: Leading zeros are usually not allowed or handled specifically. If value > k, fail.
- DP is more robust, but Greedy works here because taking more now leaves fewer chars, never hurting optimality for simple "count".

Time Complexity: O(N)
Space Complexity: O(1)
"""

def minimumPartition(s: str, k: int) -> int:
    """
    PARTITION STRING INTO SUBSTRINGS WITH VALUES AT MOST K (LeetCode)

    Objetivo:
      - Partir el string de dígitos en el menor número de substrings
        tal que el valor numérico de cada uno sea <= k.

    Estrategia Greedy:
      - Ir recorriendo el string y acumular dígitos en un número actual.
      - Si agregar el siguiente dígito hace que se pase de k, entonces
        cortamos ahí (es un partition) y empezamos uno nuevo con ese dígito.
      - Caso borde: si un solo dígito ya es mayor que k, es imposible -> return -1.
    """
    if k < 9:
        # Check rápido: si algún dígito es > k, fail
        for char in s:
            if int(char) > k:
                return -1

    count = 0
    i = 0
    n = len(s)
    
    while i < n:
        count += 1
        current_val = 0
        
        # Intentar extender el substring lo más posible
        while i < n:
            digit = int(s[i])
            new_val = current_val * 10 + digit
            
            if new_val <= k:
                current_val = new_val
                i += 1
            else:
                # Si con un solo dígito ya nos pasamos, es imposible
                if current_val == 0:
                    return -1
                # Si nos pasamos, paramos aquí y el loop exterior inicia nueva partición
                break
                
    return count
