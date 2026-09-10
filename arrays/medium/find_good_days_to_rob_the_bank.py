"""
LeetCode: Find Good Days to Rob the Bank
Dificultad: Medium
Patrón: Prefijos de rachas
Link: https://leetcode.com/problems/find-good-days-to-rob-the-bank/
Doc: docs/patrones/sumas-prefijas.md

=== ENUNCIADO ===
  security[i] son los guardias del día i. El día i es bueno para robar si:
    - hay al menos 'time' días antes de i donde la seguridad NO subió, y
    - hay al menos 'time' días después de i donde la seguridad NO bajó.
  Devuelve todos los días buenos.

=== CUÁNDO RECONOCERLO ===
  - "cuántos días seguidos antes de i cumplen X": eso es un prefijo de rachas.
  - La condición mira hacia atrás Y hacia adelante: dos pasadas, una por lado.

=== IDEA ===
  Precalcular dos arreglos en O(n) y luego responder cada día en O(1).

    antes[i]   = cuántos días seguidos venía sin subir, terminando en i
    después[i] = cuántos días seguidos sigue sin bajar, empezando en i

  antes se llena de izquierda a derecha; después, de derecha a izquierda.
  Un día es bueno si antes[i] >= time y después[i] >= time.

=== TRAZA ===
    security = [5, 3, 3, 3, 5, 6, 2]     time = 2

    i            0   1   2   3   4   5   6
    valor        5   3   3   3   5   6   2

    no subió?    -   si  si  si  no  no  si
    antes        0   1   2   3   0   0   1
                     ^-----------^
                     desde el día 1 lleva bajando o igual

    no bajó?     no  si  si  si  si  no  -
    después      0   4   3   2   1   0   0
                                 ^
                                 desde el día 3: 3 -> 5 -> 6, dos pasos

    bueno?       no  no  SI  SI  no  no  no
                         ^   ^
                         |   antes=3 >= 2 y después=2 >= 2
                         antes=2 >= 2 y después=3 >= 2

    respuesta: [2, 3]

=== COMPLEJIDAD ===
  Tiempo:  O(n)   tres pasadas
  Espacio: O(n)   los dos arreglos de rachas

=== TRAMPAS ===
  - time = 0: TODOS los días son buenos, incluidos el primero y el último.
    Es el caso que hunde las soluciones que asumen al menos un vecino.
  - "no subió" es <=, no <. Las mesetas cuentan.
  - El arreglo 'después' se llena recorriendo de derecha a izquierda.
"""

def goodDaysToRobBank(security: list[int], time: int) -> list[int]:
    """Días con racha no creciente antes y no decreciente después. Ver el encabezado."""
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
