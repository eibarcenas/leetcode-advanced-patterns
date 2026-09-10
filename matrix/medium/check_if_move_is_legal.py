"""
LeetCode: Check if Move is Legal
Dificultad: Medium
Patrón: Simulación, enumerar direcciones
Link: https://leetcode.com/problems/check-if-move-is-legal/
Doc: docs/patrones/simulacion.md

=== ENUNCIADO ===
  Tablero 8x8 con 'W', 'B' y '.'. Poner una ficha de 'color' en (rMove, cMove)
  es legal si crea al menos una "línea buena": una fila de celdas contiguas en
  alguna de las 8 direcciones, de longitud al menos 3, que empieza en la celda
  jugada, termina en una ficha del mismo color, y en medio solo tiene fichas
  del color contrario.

=== CUÁNDO RECONOCERLO ===
  - El enunciado ya describe el algoritmo. No hay que descubrir nada.
  - Lo que se mide es el cuidado con los bordes y con la condición de longitud.

=== IDEA ===
  Por cada una de las 8 direcciones, avanzar mientras se vean fichas del color
  contrario. Al detenerse:

    fuera del tablero  -> esa dirección no sirve
    celda vacía        -> no sirve
    mi color           -> sirve SI se avanzó al menos una celda contraria

  Ese "al menos una" es exactamente la condición de longitud >= 3.

=== TRAZA ===
    jugando 'W' en la celda marcada con *, mirando hacia la derecha:

      *  B  B  W        longitud 4, en medio solo B          LEGAL
      *  B  W           longitud 3, un solo B en medio       LEGAL
      *  W              longitud 2, cero contrarios          NO
      *  B  .  W        hay un hueco antes del cierre        NO
      *  B  B  B        nunca cierra con W                   NO
      *  B  B  (borde)  se acaba el tablero                  NO

    las 8 direcciones:

       (-1,-1)  (-1, 0)  (-1,+1)
              .    |    .
               .   |   .
       ( 0,-1) --- * --- ( 0,+1)
               .   |   .
              .    |    .
       (+1,-1)  (+1, 0)  (+1,+1)

=== COMPLEJIDAD ===
  Tiempo:  O(8 * 8) = O(1), el tablero es fijo
  Espacio: O(1)

=== TRAMPAS ===
  - Aceptar una línea de longitud 2: la ficha propia pegada no cuenta.
  - Escribir las 8 direcciones a mano en vez de recorrerlas con un bucle.
    El séptimo bloque copiado siempre tiene un signo mal.
  - Leer la celda antes de comprobar que está dentro del tablero.
"""

def checkMove(board: list[list[str]], rMove: int, cMove: int, color: str) -> bool:
    """Recorrer las ocho direcciones buscando una línea buena. Ver el encabezado."""
    rows = 8
    cols = 8
    dirs = [
        (0, 1), (0, -1), (1, 0), (-1, 0),
        (1, 1), (1, -1), (-1, 1), (-1, -1)
    ]
    
    op_color = 'W' if color == 'B' else 'B'
    
    for dr, dc in dirs:
        r, c = rMove + dr, cMove + dc
        count_op = 0
        
        while 0 <= r < rows and 0 <= c < cols:
            if board[r][c] == op_color:
                count_op += 1
                r += dr
                c += dc
            elif board[r][c] == color:
                # Encontramos el cierre. Debe haber al menos 1 opuesto en medio.
                if count_op >= 1:
                    return True
                else:
                    break # Inmeditamente mismo color -> invalido
            else:
                # Encontramos '.' -> invalido
                break
                
    return False
