"""
LeetCode: Check if Word Can Be Placed In Crossword
Dificultad: Medium
Patrón: Simulación en dos fases
Link: https://leetcode.com/problems/check-if-word-can-be-placed-in-crossword/
Doc: docs/patrones/simulacion.md

=== ENUNCIADO ===
  Tablero con '#' (bloqueo), ' ' (libre) y letras ya escritas. Devuelve si la
  palabra cabe horizontal o verticalmente, en cualquiera de los dos sentidos,
  en un hueco delimitado por bloqueos o por el borde, de longitud EXACTA.

=== CUÁNDO RECONOCERLO ===
  - Enunciado largo, límites pequeños, muchas condiciones.
  - En cuanto empieza a llenarse de índices, hay que partirlo en dos fases.

=== IDEA ===
  Fase 1: extraer todos los huecos, como listas de celdas.
          Las filas dan los huecos horizontales; las columnas (transponiendo
          con zip(*board)) dan los verticales.
  Fase 2: por cada hueco de longitud exactamente len(palabra), probar la
          palabra al derecho y al revés.

  Una celda encaja si está vacía o si ya tiene esa misma letra.

=== TRAZA ===
    tablero          # = bloqueo,  _ = libre

      #  _  #
      _  _  #
      #  c  _

    huecos horizontales (partiendo cada fila por '#'):
      fila 0:  [ _ ]                   longitud 1
      fila 1:  [ _ , _ ]               longitud 2
      fila 2:  [ c , _ ]               longitud 2

    huecos verticales (partiendo cada columna por '#'):
      col 0:   [ _ ]                   longitud 1
      col 1:   [ _ , _ , c ]           longitud 3
      col 2:   [ _ ]                   longitud 1

    palabra "abc", longitud 3  ->  solo el hueco de la columna 1 es candidato

      al derecho:   a  b  c   vs   _  _  c      c == c      CABE  ->  True
      al revés:     c  b  a   vs   _  _  c      a != c      no

    Longitud exacta, no "al menos":

      hueco [ _ , _ , _ ]  y palabra "ab"
      la palabra deja una celda libre dentro del hueco  ->  NO cabe

=== COMPLEJIDAD ===
  Tiempo:  O(m*n)   cada celda se mira una vez por filas y una por columnas
  Espacio: O(m*n)   la transposición

=== TRAMPAS ===
  - Aceptar huecos más largos que la palabra.
  - Olvidar el sentido inverso.
  - Olvidar el último hueco de cada línea, el que no termina en '#' sino en
    el borde. Es el error que solo aparece en algunos tableros.
"""

def placeWordInCrossword(board: list[list[str]], word: str) -> bool:
    """Extraer huecos y probar la palabra en ambos sentidos. Ver el encabezado."""
    
    n = len(word)
    
    # Helper para verificar coincidencia
    def check(segment, target):
        for s_char, t_char in zip(segment, target):
            if s_char != ' ' and s_char != t_char:
                return False
        return True

    # Generar iterables de líneas (filas y columnas)
    rows = board
    cols = list(zip(*board))
    
    # Iterar sobre todas las líneas (normales y transpuestas)
    for line in rows + cols:
        # Convertir línea a string y luego separar
        # Nota: La matriz tiene caracteres individuales.
        # Hacemos split manual o iterativo.
        
        # Estrategia robusta: recorrer la línea e identificar segmentos
        segment = []
        for char in line:
            if char == '#':
                if len(segment) == n:
                    if check(segment, word) or check(segment, word[::-1]):
                        return True
                segment = []
            else:
                segment.append(char)
                
        # Verificar último segmento
        if len(segment) == n:
             if check(segment, word) or check(segment, word[::-1]):
                return True
                
    return False
