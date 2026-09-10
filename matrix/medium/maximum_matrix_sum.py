"""
LeetCode: Maximum Matrix Sum
Dificultad: Medium
Patrón: Greedy con invariante
Link: https://leetcode.com/problems/maximum-matrix-sum/
Doc: docs/patrones/greedy.md

=== ENUNCIADO ===
  Tienes una matriz n x n. La operación permitida es elegir DOS celdas
  adyacentes y multiplicar ambas por -1. Puedes repetirla cuantas veces quieras.
  Devuelve la suma maxima alcanzable.

=== CUÁNDO RECONOCERLO ===
  - "puedes repetir la operación cuantas veces quieras": no hay que buscar
    la secuencia de operaciones, hay que encontrar qué se conserva.
  - La operación toca dos elementos a la vez: sospecha de una paridad.

=== IDEA ===
  Dos cosas no cambian nunca:
    1. el valor absoluto de cada celda
    2. la PARIDAD del número de negativos (cambian 0, 2 o -2 a la vez)

  Con eso la respuesta es una fórmula, sin simular nada:
    negativos par   ->  suma de todos los |valor|
    negativos impar ->  suma de |valor| - 2 * min|valor|

=== TRAZA ===
    matriz             negativos = 2 (PAR)
     1 -1              suma_abs = 1+1+1+1 = 4
    -1  1              respuesta = 4

    matriz             negativos = 3 (IMPAR)
     1  2  3           suma_abs = 18
    -1 -2 -3           min_abs  = 1
     1  2  3           respuesta = 18 - 2*1 = 16
                                        ^
                       el negativo que sobra deja de aportar +1
                       y pasa a restar 1: la penalización es 2*min_abs

  Por qué se puede mover el signo a la celda que uno quiera:

     -1  .  .          voltear (-1, vecino) empuja el negativo un paso
      .  .  .          hacia donde haga falta. Con suficientes pasos,
      .  .  5          dos negativos acaban juntos y se cancelan.

=== COMPLEJIDAD ===
  Tiempo:  O(m*n)   una sola pasada
  Espacio: O(1)

=== TRAMPAS ===
  - El min_abs se toma sobre TODA la matriz, no solo sobre los negativos:
    el signo se puede transferir a cualquier celda.
  - Si hay un cero, min_abs = 0 y la penalización desaparece.
  - Una matriz 1x1 no admite ninguna operación: [[-1]] responde -1.
"""

def maxMatrixSum(matrix: list[list[int]]) -> int:
    """Maximiza la suma volteando pares adyacentes. Ver el encabezado del archivo."""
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
