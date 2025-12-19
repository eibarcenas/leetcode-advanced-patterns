"""
LeetCode: Best Team With No Conflicts
Difficulty: Medium
Category: Arrays / DP
Link: https://leetcode.com/problems/best-team-with-no-conflicts/

Approach:
- Sort players by age, then score
- Apply LIS-style DP
- dp[i] = max score ending at player i

Time Complexity: O(n^2)
Space Complexity: O(n)
"""


def bestTeamScore(scores, ages):
    """
    BEST TEAM WITH NO CONFLICTS (LeetCode)

    Tenemos jugadores con (edad, puntos).
    Regla (sin conflictos):
      - Si alguien es más joven que otro en el equipo,
        entonces su puntaje NO puede ser mayor que el del mayor.
    Objetivo:
      - Elegir un subconjunto (equipo) que cumpla la regla y maximice la suma de puntos.

    Idea sencilla:
      1) Ordenamos por edad (y luego por puntos) para que, al recorrer de izquierda a derecha,
         las edades ya no causen conflicto.
      2) Después solo cuidamos que los puntos NO disminuyan cuando vamos armando el equipo.
      3) Usamos una "memoria" por cada jugador i:
         mem[i] = mejor suma de puntos posible si el jugador i es el ÚLTIMO del equipo.
    """

    # 1) Unimos edades y puntos en pares (edad, puntos)
    #    zip(ages, scores) crea tuplas: (edad0, puntos0), (edad1, puntos1), ...
    # 2) sorted(...) los ordena:
    #    - primero por edad ascendente
    #    - si la edad empata, por puntos ascendente
    # Esto es clave: al estar ordenados así, si i > j entonces age_i >= age_j,
    # o sea: el jugador i NO es más joven que j (es igual o mayor).
    players = sorted(zip(ages, scores))

    # n es el número total de jugadores
    n = len(players)

    # mem[i] guardará un número:
    # "la mejor suma de puntos de un equipo válido si el jugador i es el último"
    mem = [0] * n

    # Recorremos cada jugador i como posible "último" del equipo
    # range(n) significa: 0, 1, 2, ..., n-1
    for i in range(n):
        # Tomamos los datos del jugador i
        age_i, score_i = players[i]

        # Caso base:
        # Si el jugador i juega SOLO, el mejor equipo que termina en i vale score_i
        mem[i] = score_i

        # Ahora intentamos mejorar mem[i] uniéndolo con equipos anteriores.
        # range(i) significa: 0, 1, 2, ..., i-1 (solo jugadores ANTES que i)
        for j in range(i):
            age_j, score_j = players[j]

            # Como ya ordenamos por edad, age_j <= age_i siempre se cumple (porque j < i).
            # Entonces el único conflicto que puede existir es de PUNTOS:
            #
            # Para no tener conflicto:
            # score_j debe ser <= score_i
            #
            # (Si el anterior tuviera más puntos, un joven con más puntos que un mayor
            # rompería la regla en algún punto del equipo.)
            if score_j <= score_i:
                # Opción A: quedarnos con lo que ya teníamos en mem[i]
                current_best = mem[i]

                # Opción B: tomar el mejor equipo que terminaba en j (mem[j])
                # y agregar al jugador i (sumamos score_i)
                new_option = mem[j] + score_i

                # Nos quedamos con la opción que tenga más puntos
                mem[i] = max(current_best, new_option)

                # Nota importante:
                # - score_i son SOLO los puntos del jugador i
                # - mem[j] ya incluye la suma del equipo que termina en j
                # Por eso sumamos mem[j] + score_i (equipo anterior + jugador actual)

    # El mejor equipo puede terminar en cualquier jugador,
    # así que la respuesta final es el máximo de mem
    return max(mem)
