"""
LeetCode: Maximum Matrix Sum
Difficulty: Medium
Category: Matrix / Greedy
Link: https://leetcode.com/problems/maximum-matrix-sum/

Approach:
- We can flip signs of any two adjacent elements.
- This means we can "move" a negative sign from one cell to any adjacent cell.
- By extension, we can move a negative sign anywhere in the matrix.
- We can pair up two negative signs to cancel them out.
- Result:
  - If count of negative numbers is EVEN, we can make ALL numbers positive.
  - If count is ODD, one number must remain negative. We pick the one with smallest absolute value.

Time Complexity: O(M * N)
Space Complexity: O(1)
"""

def maxMatrixSum(matrix: list[list[int]]) -> int:
    """
    MAXIMUM MATRIX SUM (LeetCode)

    Objetivo:
      - Maximizar la suma de elementos de la matriz.
      - Operación permitida: multiplicar por -1 dos elementos adyacentes.

    Estrategia Greedy:
      - La operación permite "transportar" el signo negativo por toda la matriz y anularlo con otro negativo.
      - Si hay una cantidad PAR de números negativos, podemos eliminarlos todos (hacerlos positivos).
      - Si hay una cantidad IMPAR, siempre quedará UNO negativo.
      - Para maximizar la suma, ese "uno" que queda negativo debe ser el que tenga el MENOR valor absoluto de TODA la matriz (incluso si originalmente era positivo, podemos transferirle el signo).
    """
    total_sum = 0
    min_abs = float('inf')
    neg_count = 0
    
    for row in matrix:
        for val in row:
            total_sum += abs(val)
            min_abs = min(min_abs, abs(val))
            if val < 0:
                neg_count += 1
                
    # Si la cantidad de negativos es par, la suma total de absolutos es la respuesta.
    # Si es impar, restamos 2 veces el min_abs (una porque lo sumamos antes como positivo, y otra para restarlo efectivamente).
    if neg_count % 2 == 0:
        return total_sum
    else:
        return total_sum - 2 * min_abs
