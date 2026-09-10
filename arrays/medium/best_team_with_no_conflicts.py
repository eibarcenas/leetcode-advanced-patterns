"""
LeetCode: Best Team With No Conflicts
Dificultad: Medium
Patrón: Ordenar para convertirlo en LIS con pesos
Link: https://leetcode.com/problems/best-team-with-no-conflicts/
Doc: docs/patrones/dp-subsecuencias.md

=== ENUNCIADO ===
  Cada jugador tiene edad y puntaje. Hay conflicto si un jugador MÁS JOVEN
  tiene puntaje ESTRICTAMENTE MAYOR que uno más viejo del mismo equipo.
  Elige el equipo sin conflictos con la mayor suma de puntajes.

=== CUÁNDO RECONOCERLO ===
  - Restricción entre pares de elementos con dos atributos.
  - Ordenar por uno de los atributos convierte la restricción cruzada en una
    restricción de orden, y entonces es una LIS.

=== IDEA ===
  1. Ordenar por (edad, puntaje) ascendente.
     Después de ordenar, si j viene antes que i, la edad de j no es mayor.
     El único conflicto que puede quedar es de puntaje.
  2. dp[i] = mejor suma de un equipo válido que TERMINA en el jugador i
     dp[i] = puntaje[i] + max(dp[j]) sobre j < i con puntaje[j] <= puntaje[i]
  3. Respuesta = max(dp).

=== TRAZA ===
    scores = [4, 5, 6, 5],  ages = [2, 1, 2, 1]

    pares (edad, puntaje) ordenados:
       (1,5)  (1,5)  (2,4)  (2,6)
         0      1      2      3

    i=0  (1,5)   dp[0] = 5
    i=1  (1,5)   j=0: 5 <= 5    dp[1] = 5 + 5 = 10
    i=2  (2,4)   j=0: 5 <= 4 no
                 j=1: 5 <= 4 no   dp[2] = 4
    i=3  (2,6)   j=0: 5 <= 6     5 + 6 = 11
                 j=1: 5 <= 6     10 + 6 = 16
                 j=2: 4 <= 6     4 + 6 = 10
                                  dp[3] = 16

    respuesta = 16

  Por qué el desempate del ordenamiento importa:

    misma edad, puntajes 9 y 2
      orden (30,9) (30,2)  ->  9 <= 2 es falso: se descartan entre sí
      orden (30,2) (30,9)  ->  2 <= 9: van juntos, que es lo correcto
                               (misma edad nunca es conflicto)

=== COMPLEJIDAD ===
  Tiempo:  O(n^2) tras un O(n log n) de ordenamiento
  Espacio: O(n)

=== TRAMPAS ===
  - Ordenar solo por edad y dejar el desempate al azar.
  - Usar < en vez de <= al comparar puntajes: dos jugadores con el mismo
    puntaje nunca están en conflicto.
  - Devolver dp[n-1] en vez de max(dp).
"""


def bestTeamScore(scores, ages):
    """Ordenar por edad y luego LIS con pesos. Ver el encabezado del archivo."""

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
