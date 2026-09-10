"""
LeetCode: Move Pieces to Obtain a String
Dificultad: Medium
Patrón: Dos punteros
Link: https://leetcode.com/problems/move-pieces-to-obtain-a-string/
Doc: docs/patrones/dos-punteros.md

=== ENUNCIADO ===
  Dos cadenas de la misma longitud formadas por 'L', 'R' y '_'.
  Una 'L' puede moverse a la izquierda si tiene un hueco; una 'R', a la derecha.
  Devuelve si start se puede transformar en target.

=== CUÁNDO RECONOCERLO ===
  - Dos secuencias que hay que emparejar elemento a elemento, con relleno
    que se ignora.
  - Piezas que no pueden atravesarse: el orden relativo es invariante.

=== IDEA ===
  'L' y 'R' no pueden cruzarse, así que la secuencia de piezas ignorando los
  huecos tiene que ser idéntica en ambas cadenas. Cumplido eso, basta comparar
  la pieza k-ésima de una con la k-ésima de la otra y verificar la dirección.

    'L' solo va a la izquierda  ->  se exige  i_start >= i_target
    'R' solo va a la derecha    ->  se exige  i_start <= i_target

=== TRAZA ===
    start  = "_L__R__R_"
    target = "L______RR"

    start:   _ L _ _ R _ _ R _
               ^i=1     ^i=4   ^i=7
    target:  L _ _ _ _ _ _ R R
             ^j=0             ^j=7 ^j=8

    par 1:  L vs L   es 'L': 1 >= 0   ok
    par 2:  R vs R   es 'R': 4 <= 7   ok
    par 3:  R vs R   es 'R': 7 <= 8   ok
    los dos punteros se agotan a la vez  ->  True

  Por qué no se pueden cruzar:

      R L        R empuja a la derecha, L a la izquierda.
      -> <-      Ya están pegadas: bloqueo mutuo, "RL" nunca sera "LR".

=== COMPLEJIDAD ===
  Tiempo:  O(n)   cada puntero avanza a lo mucho n veces
  Espacio: O(n)   por el replace de comprobación; O(1) si se compara al vuelo

=== TRAMPAS ===
  - Terminar sin verificar que AMBOS punteros llegaron al final: "LR" contra
    "L" pasa el resto de comprobaciones.
  - Invertir las desigualdades. Regla: 'L' mira a la izquierda, así que en
    start tiene que estar más a la derecha (o igual) que en target.
  - Comparar las cadenas completas incluyendo los huecos.
"""

def canChange(start: str, target: str) -> bool:
    """Dos punteros sobre las piezas, saltando huecos. Ver el encabezado del archivo."""
    if start.replace('_', '') != target.replace('_', ''):
        return False
        
    n = len(start)
    s_idx = 0
    t_idx = 0
    
    while s_idx < n and t_idx < n:
        # Encontrar siguiente pieza en start
        while s_idx < n and start[s_idx] == '_':
            s_idx += 1
            
        # Encontrar siguiente pieza en target
        while t_idx < n and target[t_idx] == '_':
            t_idx += 1
            
        # Si llegamos al final en ambos, todo bien (ya validamos el replace antes)
        if s_idx == n and t_idx == n:
            return True
            
        # Si uno termina y el otro no (no debería pasar por el replace check, pero por seguridad)
        if s_idx == n or t_idx == n:
            return False
            
        # Verificar restricciones de movimiento
        piece = start[s_idx]
        
        if piece == 'L':
            # Solo puede moverse a la izq -> start debe ser >= target
            if s_idx < t_idx:
                return False
        elif piece == 'R':
            # Solo puede moverse a la der -> start debe ser <= target
            if s_idx > t_idx:
                return False
                
        s_idx += 1
        t_idx += 1
        
    return True
